from html.parser import HTMLParser

class TagPrinter(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag == 'img':
            attribute_names = []

            for attribute in attrs:
                attribute_names.append(attribute[0])

            print(attribute_names)

            if 'alt' not in attribute_names:
                print('Image is missing an alt attribute')

with open('sample_page.html', mode='r') as page_file:
    html_text = page_file.read()

parser = TagPrinter()
parser.feed(html_text)