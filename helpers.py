
class FormatInput:

    @staticmethod
    def format_input(input):
        input_formated = ''
        for char in input:
            if char.isdigit():
                input_formated += char
        return input_formated