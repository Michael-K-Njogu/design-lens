# Main entry point for the Design Lens application

project_name = 'DesignLens' 
greeting = f'Hello, {project_name}!'

# Print the greeting message to the console
print(greeting)

# Display the greeting using an f-string
print(f'Hello, {project_name}!')

# Display the greeting using the format method
print('Hello, {}!'.format(project_name))

with open('audit_checks.txt', mode='r') as checklist_file:
    check_text = checklist_file.read()

audit_checks = check_text.split(',')
print(audit_checks)

check_count = len(audit_checks)

completed_checks = []

finished_check = audit_checks.pop(1)
len(audit_checks)
print(f'{finished_check} has been completed. {len(audit_checks)} audit checks remain.')

completed_checks.append(finished_check)
print(completed_checks)
print(audit_checks)

alphabetical_checks = audit_checks[:]
alphabetical_checks.sort()
print(audit_checks)
print(alphabetical_checks)

finished_check_3 = audit_checks.pop()
completed_checks.append(finished_check_3)

completed_text = ', '.join(completed_checks)
print(f'Completed checks: {completed_text}')

remaining_text = ', '.join(audit_checks)
print(f'Remaining checks: {remaining_text}')

completed_count = check_count - len(audit_checks)
completion_percentage = completed_count / check_count * 100

print('Audit progress: {:1.1f}%\nChecks remaining: {}'.format(completion_percentage, len(audit_checks)))

if len(audit_checks) == 0:
    print('All audit checks are complete')
else:
    print(f'Remaining checks: {remaining_text}')


