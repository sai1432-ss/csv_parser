
import io
class CustomCsvReader:
    """
    A custom CSV reader that parses a file stream character-by-character.
    It functions as an iterator, yielding one row (list of strings) at a time.
    """

    def __init__(self, file_obj):
        """
        Initialize the reader with an open file object.
        """
        self.file_obj = file_obj
        self._generator = self._parse_csv()

    def __iter__(self):
        return self

    def __next__(self):
        return next(self._generator)

    def _parse_csv(self):
        """
        The core state machine generator. Reads characters one by one
        to handle quotes, escaped quotes, and newlines correctly.
        """
        field_buffer = []
        row = []
        in_quotes = False
        
        while True:
            char = self.file_obj.read(1)
            
            if not char:
                # If we have leftover data in buffer or row, yield it
                if field_buffer or row:
                    row.append("".join(field_buffer))
                    yield row
                break

            if in_quotes:
                if char == '"':
                    # Check next character to see if it is an escaped quote ("")
                    next_char = self.file_obj.read(1)
                    if next_char == '"':
                        field_buffer.append('"') # It was an escaped quote
                    else:

                        in_quotes = False
                        # Handle the character immediately following the closing quote
                        if next_char == ',':
                            row.append("".join(field_buffer))
                            field_buffer = []
                        elif next_char == '\n':
                            row.append("".join(field_buffer))
                            field_buffer = []
                            yield row
                            row = []
                        elif not next_char:
                            # End of file after closing quote
                            pass 
                        else:
                            # Edge case: text appearing after a closing quote but before a delimiter
                            field_buffer.append(next_char)
                else:
                    field_buffer.append(char)
            
            else: # Not in quotes
                if char == '"':
                    in_quotes = True
                elif char == ',':
                    row.append("".join(field_buffer))
                    field_buffer = []
                elif char == '\n':
                    row.append("".join(field_buffer))
                    field_buffer = []
                    yield row
                    row = []
                elif char == '\r':
                    # Handle Windows newlines (\r\n) by ignoring the carriage return
                    continue
                else:
                    field_buffer.append(char)


class CustomCsvWriter:
    """
    A custom CSV writer that formats lists of strings into CSV format,
    handling quoting and escaping automatically.
    """

    def __init__(self, file_obj):
        self.file_obj = file_obj

    def _prepare_field(self, field):
    
        #Helper function to escape and quote a field if necessary.
        # Convert non-string data to string
        field_str = str(field)
        
        # Rules: Quote if it contains comma, double quote, or newline
        if ',' in field_str or '"' in field_str or '\n' in field_str:
            # Escape existing double quotes by replacing " with ""
            escaped_field = field_str.replace('"', '""')
            return f'"{escaped_field}"'
        
        return field_str

    def writerow(self, row):
       # Writes a single row (list of items) to the file.
        processed_row = [self._prepare_field(field) for field in row]
        line = ",".join(processed_row) + "\n"
        self.file_obj.write(line)

    def writerows(self, rows):
       ## Writes multiple rows to the file.
        for row in rows:
            self.writerow(row)