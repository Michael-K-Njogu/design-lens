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

    def handle_starttag(self,tag,attrs):
        if tag == 'img':

            attribute_names = []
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

    warnings_text = '\n'.join(parser.warnings)
    summary = build_automated_summary(warnings_text)
    return summary

if __name__ == '__main__':
    with open('sample_page.html', mode='r') as page_file:
        html_text = page_file.read()

    summary = inspect_html(html_text)
    print(summary)