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

next_check = audit_checks[2]
print(f'Next check: {next_check}')

print(audit_checks[2])
