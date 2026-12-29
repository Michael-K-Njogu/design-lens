from html.parser import HTMLParser

def build_automated_summary(warnings_text):
    if warnings_text == '':
        automated_summary = 'Automated checks:\nNo automated warnings found on this page.'
    else:
        automated_summary = f'Automated checks:\n{warnings_text}'   
    return automated_summary 
class TagPrinter(HTMLParser):

    def __init__(self):
        super().__init__()
        self.warnings = []
        self.image_count = 0
        self.inside_title = False
        self.title_text = ''
        self.title_count = 0
        self.description_text = ''
        self.description_count = 0
        self.lang_found = False
        self.lang_value = ''
        self.html_tag_found = False
        self.h1_count = 0
        self.h1_found = False
        self.inside_h1 = False
        self.h1_text = ''
        self.h1_headings = []

    def handle_starttag(self,tag,attrs):

        is_description = False

        if tag == 'html':
            self.html_tag_found = True
            for attribute_name, attribute_value in attrs:

                if attribute_name == 'lang':
                    self.lang_found = True

                    if attribute_value is not None:
                        self.lang_value = attribute_value        

        if tag == 'meta':
            is_description = False

            for attribute_name, attribute_value in attrs:
                if attribute_name == 'name' and attribute_value is not None:
                    if attribute_value.lower() == 'description':
                        is_description = True

            if is_description:
                self.description_count += 1

                if self.description_count == 1:
                    for attribute_name, attribute_value in attrs:
                        if attribute_name == 'content' and attribute_value is not None:
                            self.description_text = attribute_value

        if tag == 'title':
            self.title_count += 1

            if self.title_count == 1:
                self.inside_title = True

        if tag == 'h1':
            self.h1_text = ''
            self.h1_position = self.getpos()
            self.inside_h1 = True
            self.h1_count += 1

        if tag == 'img':

            attribute_names = []
            self.image_count += 1
            image_source = 'unknown source'

            for attribute in attrs:
                attribute_name, attribute_value = attribute
                attribute_names.append(attribute_name)
                if attribute_name == 'src' and attribute_value is not None and attribute_value.strip() != '':
                    image_source = attribute_value

            if 'alt' not in attribute_names:
                line_number, offset = self.getpos()
                column_number = offset + 1
                self.warnings.append(f'The image \'{image_source}\' is missing an alt attribute (line {line_number}, column {column_number})')

    def handle_endtag(self, tag):
        if tag == 'title':
            self.inside_title = False

        if tag == 'h1' and self.inside_h1:
            self.h1_headings.append((self.h1_text, self.h1_position))
            self.inside_h1 = False

    def handle_data(self, data):
        if self.inside_title:
            self.title_text += data

        if self.inside_h1:
            self.h1_text += data

def inspect_html(html_text):

    parser = TagPrinter()
    parser.feed(html_text)

    # Check if the <html> tag has a lang attribute
    clean_lang = parser.lang_value.strip()    

    if parser.html_tag_found == False:
        parser.warnings.append('No opening <html> tag found.')
    elif parser.lang_found == False:
        parser.warnings.append('The HTML tag is missing a lang attribute.')
    elif clean_lang == '':
        parser.warnings.append('The lang attribute value is empty.')

    # Check if the <title> tag is present and has content
    clean_title = parser.title_text.strip()
    if parser.title_count == 0:
        parser.warnings.append('The HTML file is missing a title tag.')
    elif clean_title == '':
        parser.warnings.append('The HTML title is blank.')

    # Check for duplicate title tags
    if parser.title_count > 1:
        parser.warnings.append('The HTML file contains multiple title tags.')

    # Check if the meta description is present and has content
    clean_description = parser.description_text.strip()
    if parser.description_count == 0:
        parser.warnings.append('The HTML file is missing a meta description tag.')
    elif clean_description == '':
        parser.warnings.append('The HTML meta description is blank.')

    # Check for duplicate meta descriptions
    if parser.description_count > 1:
        parser.warnings.append('The HTML file contains multiple meta description tags.')

    if parser.h1_count == 0:
        parser.warnings.append('No <h1> tag found in the HTML file.')
    elif parser.h1_count > 1:
        parser.warnings.append(f'Your page has {parser.h1_count} <h1> headings.')

    for heading_text, position in parser.h1_headings:
        clean_heading = heading_text.strip()
        if clean_heading == '':
            line_number, offset = position
            column_number = offset + 1
            parser.warnings.append(f'The <h1> heading is blank (line {line_number}, column {column_number})')
        print(clean_heading)        

    # Display counts
    image_count_line = f'Images scanned: {parser.image_count}'
    warning_count = len(parser.warnings)
    count_line = f'Warnings found: {warning_count}'

    warnings_text = '\n'.join(parser.warnings)

    if parser.image_count == 0 and warning_count == 0:
        summary = 'Automated checks:\nNo images found in the HTML file.'
    else:
        summary = build_automated_summary(warnings_text)

    summary = f'{image_count_line}\n{count_line}\n\n{summary}'

    if clean_lang != '':
        language_line = f'Page language: {clean_lang}'
        summary = f'{language_line}\n{summary}'

    if clean_description != '':
        description_line = f'Meta description: {clean_description}'
        summary = f'{description_line}\n{summary}'    

    if clean_title != '':
        title_line = f'Page title: {clean_title}'    
        summary = f'{title_line}\n{summary}'

    return summary

if __name__ == '__main__':
    with open('sample_page.html', mode='r') as page_file:
        html_text = page_file.read()

    summary = inspect_html(html_text)
    print(summary)