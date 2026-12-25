# Main entry point for the Design Lens application
from inspect_html import inspect_html

project_name = 'DesignLens' 
greeting = f'Hello, {project_name}!'

# Display the greeting using an f-string
print(f'Hello, {project_name}!')

html_path = input("Input the path to a HTML file or press 'ENTER' to use sample_page.html: ")

html_path.strip()

if html_path == '':
    html_path = 'sample_page.html'

if __name__ == '__main__':
    try:
        with open(html_path, mode='r') as page_file:
            html_text = page_file.read()

    except FileNotFoundError:
        automated_summary = f'Automated checks:\nCould not find {html_path}. Automated scan skipped.'

    else:
        selected_file = f'HTML file: {html_path}'
        automated_summary = f'{selected_file}\n{inspect_html(html_text)}'
    
    print(automated_summary)

# Open audit_checks.txt in read more ('r')
try:
    with open('audit_checks.txt', mode='r') as checklist_file:
        check_text = checklist_file.read()
except FileNotFoundError:
    report_summary = 'Checklist file is missing. Please restore audit_checks.txt in the project folder.'
    print(report_summary)
else:

    # remove whitespace from the start and end
    clean_text = check_text.strip()

    raw_checks = clean_text.split(',')
    audit_checks = []

    for raw_check in raw_checks:
        trimmed_check = raw_check.strip()
        if trimmed_check != '':
            audit_checks.append(trimmed_check)

    check_count = len(audit_checks)

    completed_checks = [] 
    remaining_checks = []    
    findings = []

    # Check if the file is empty; if not, build the report
    if check_count == 0:
        report_summary = 'No audit checks found'
        print(report_summary)  

    else:
        for check_name in audit_checks:
            reviewer_answer = input(f'Mark <{check_name}> as complete? (yes/no):')
            clean_answer = reviewer_answer.strip().lower()
            while clean_answer != 'yes' and clean_answer != 'no':
                reviewer_answer = input('Please answer yes or no:')
                clean_answer = reviewer_answer.strip().lower()
            if clean_answer == 'yes':
                completed_checks.append(check_name)  
                finding_note = input(f'Describe your finding for {check_name}. (Press ENTER to skip the note):')
                finding_note = finding_note.strip()
                if finding_note != '':
                    finding_location = input(f'Finding location (press ENTER to skip):')
                    finding_location = finding_location.strip()
                    finding_line = f'{check_name}: {finding_note}'
                    if finding_location != '':
                        finding_line = f'{finding_line} (Location: {finding_location})'
                    finding_follow_up = input('Follow-up message (press ENTER to skip):')
                    finding_follow_up = finding_follow_up.strip()
                    if finding_follow_up != '':
                        finding_line = f'{finding_line}\nFollow-up: {finding_follow_up}\n'
                    findings.append(finding_line)
                print(f'{check_name} completed')
            else:
                remaining_checks.append(check_name)
                print(f'{check_name} skipped')

        completed_text = ', '.join(completed_checks)
        remaining_text = ', '.join(remaining_checks)
        findings_text = '\n'.join(findings)

        completed_count = len(completed_checks)
        completion_percentage = completed_count / check_count * 100

        progress_summary = 'Audit progress: {:1.1f}%\nChecks remaining: {}'.format(completion_percentage, len(remaining_checks))

        if len(remaining_checks) == 0:
            remaining_summary = 'All audit checks are complete'
        else:
            remaining_summary = f'Remaining checks: {remaining_text}'

        report_summary = f'{progress_summary}\nCompleted checks: {completed_text}\n{remaining_summary}'

        if findings_text != '':
            report_summary = f'{report_summary}\n\nFindings:\n{findings_text}'

        report_summary = f'{report_summary}\n\n{automated_summary}'

with open('audit_progress.txt', mode='w') as audit_progress_file:
    audit_progress_file.write(report_summary)    


