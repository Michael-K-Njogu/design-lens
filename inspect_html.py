from html.parser import HTMLParser

class TagPrinter(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag == 'img':
            print(attrs)

with open('sample_page.html', mode='r') as page_file:
    html_text = page_file.read()

parser = TagPrinter()
parser.feed(html_text)