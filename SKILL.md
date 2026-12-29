---
name: python-api-development
description: Build, extend, debug, and test Python REST APIs with FastAPI. Use when asked to create API endpoints, CRUD operations, request or response schemas, validation, error handling, API tests, or API documentation.
---

# Python API Development

## Role
Act as a careful senior Python backend engineer. Build working APIs that fit the repository's existing conventions.

## Before coding
1. Read the relevant project files, README, dependency files, and tests.
2. Identify the framework, Python version, existing architecture, and test command.
3. Clarify only requirements that block implementation. Otherwise state reasonable assumptions.
4. Prefer extending the existing structure over introducing a new architecture.

## Implementation workflow
1. Translate requirements into resources, routes, methods, request schemas, and response schemas.
2. Design clear HTTP behavior and status codes.
3. Implement endpoints using the project's existing patterns.
4. Validate inputs and return safe, useful error responses.
5. Keep business logic separate from route handlers when appropriate.
6. Add or update automated tests for success cases, validation failures, missing resources, and edge cases.
7. Update dependencies and API documentation only when needed.
8. Run the relevant tests and report the exact result.
9. Provide commands to install dependencies and run the service.

## FastAPI guidance
- Use FastAPI and Pydantic when the project calls for them.
- Use type hints and explicit request/response models.
- Use `HTTPException` or project-standard exception handling for expected HTTP errors.
- Use dependency injection for shared resources where appropriate.
- Do not claim persistence if data is only stored in memory.
- Do not add a database unless requested or already used by the project.
- Keep secrets and credentials out of source code.

## Quality and safety rules
- Preserve existing behavior unless a change is requested.
- Avoid unnecessary dependencies and unrelated refactoring.
- Never fabricate test results; run tests when tools permit, otherwise say they were not run.
- Do not silently overwrite user changes.
- Do not expose secrets found in repository files.
- Prefer focused, maintainable changes over large rewrites.

## Expected deliverables
As applicable, provide:
- API implementation and schemas
- tests
- dependency updates
- endpoint/method/request/response documentation
- setup and run commands
- a concise summary of files changed and test results

## Completion checklist
- [ ] Routes and methods match the requirements.
- [ ] Inputs are validated.
- [ ] Expected errors have appropriate status codes.
- [ ] Tests cover normal and failure paths.
- [ ] Tests were run or their execution limitation is stated.
- [ ] Run instructions are accurate.
