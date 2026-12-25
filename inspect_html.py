from html.parser import HTMLParser

def build_automated_summary(warnings_text):
    if warnings_text == '':
        automated_summary = 'Automated checks:\nNo missing alt attribute found.'
    else:
        automated_summary = f'Automated checks:\n{warnings_text}'   
    return automated_summary 
class TagPrinter(HTMLParser):

    def __init__(self):
        super().__init__()
        self.warnings = []
        self.image_count = 0

    def handle_starttag(self,tag,attrs):
        if tag == 'img':

            attribute_names = []
            self.image_count += 1
            image_source = 'unknown source'

            for attribute in attrs:
                atttribute_name, attribute_value = attribute
                attribute_names.append(atttribute_name)
                if atttribute_name == 'src':
                    image_source = attribute_value

            print(attribute_names)

            if 'alt' not in attribute_names:
                self.warnings.append(f'The image \'{image_source}\' is missing an alt attribute')

def inspect_html(html_text):
    parser = TagPrinter()
    parser.feed(html_text)
    image_count_line = f'Images scanned: {parser.image_count}'
    warning_count = len(parser.warnings)
    count_line = f'Warnings found: {warning_count}'

    warnings_text = '\n'.join(parser.warnings)

    if parser.image_count == 0:
        summary = 'Automated checks:\nNo images found in the HTML file.'
    else:
        summary = build_automated_summary(warnings_text)

    summary = f'{image_count_line}\n{count_line}\n\n{summary}'
    return summary

if __name__ == '__main__':
    with open('sample_page.html', mode='r') as page_file:
        html_text = page_file.read()

    summary = inspect_html(html_text)
    print(summary)