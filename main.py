# Main entry point for the Design Lens application

project_name = 'DesignLens' 
greeting = f'Hello, {project_name}!'

# Print the greeting message to the console
print(greeting)

# Display the greeting using an f-string
print(f'Hello, {project_name}!')

# Display the greeting using the format method
print('Hello, {}!'.format(project_name))

audit_checks = ['Page title', 'Image alt text', 'Heading order']

next_check = audit_checks[1]
print(f'Next check: {next_check}')

print(audit_checks[2])

current_page = 'Home page'
print(f'Review {current_page} - check {next_check}')

check_text = "Page title,Image alt text,Heading order"
audit_checks = check_text.split(',')
print(audit_checks)

check_count = len(audit_checks)
print(f'Checks to review: {check_count}')

finished_check = audit_checks.pop(1)
len(audit_checks)
print(f'{finished_check} has been completed. {len(audit_checks)} audit checks remain.')
audit_checks.sort()
print(audit_checks)
