# CLI Contract: Console-Based Todo Application

## Overview
This document specifies the command-line interface contract for the console-based todo application, defining the expected commands, parameters, and responses.

## Command Format
The application follows a simple command format:
```
<command> [arguments...]
```

## Commands Specification

### ADD Command
**Syntax**: `add "<title>" ["<description>"]`

**Description**: Creates a new todo item with the specified title and optional description.

**Parameters**:
- `title` (required): A string representing the title of the todo item
- `description` (optional): A string providing additional details about the task

**Response**:
- Success: "Added todo #<id>: <title>"
- Error: "Error: <error_message>"

**Validation**:
- Title must not be empty or whitespace-only
- If provided, description must be a valid string

### LIST Command
**Syntax**: `list`

**Description**: Displays all existing todo items with their details.

**Parameters**: None

**Response**:
- Success: A formatted list of all todo items showing ID, completion status, title, and description
- If no todos exist: "No todos found."

### UPDATE Command
**Syntax**: `update <id> "<new_title>" ["<new_description>"]`

**Description**: Updates an existing todo item with new title and optional description.

**Parameters**:
- `id` (required): Integer identifier of the todo item to update
- `new_title` (required): New title for the todo item
- `new_description` (optional): New description for the todo item

**Response**:
- Success: "Updated todo #<id>"
- Error: "Error: <error_message>"

**Validation**:
- ID must correspond to an existing todo item
- New title must not be empty or whitespace-only

### COMPLETE Command
**Syntax**: `complete <id>`

**Description**: Toggles the completion status of a todo item.

**Parameters**:
- `id` (required): Integer identifier of the todo item to update

**Response**:
- Success: "Marked todo #<id> as <complete/incomplete>"
- Error: "Error: <error_message>"

**Validation**:
- ID must correspond to an existing todo item

### DELETE Command
**Syntax**: `delete <id>`

**Description**: Removes a todo item from the list.

**Parameters**:
- `id` (required): Integer identifier of the todo item to delete

**Response**:
- Success: "Deleted todo #<id>"
- Error: "Error: <error_message>"

**Validation**:
- ID must correspond to an existing todo item

### EXIT Command
**Syntax**: `exit`

**Description**: Exits the application.

**Parameters**: None

**Response**: "Goodbye!"

## Error Handling
The application will respond to invalid commands or parameters with an error message in the format:
```
Error: <descriptive_error_message>
```

## Validation Rules
- All string inputs are validated to prevent empty or whitespace-only values where inappropriate
- All ID parameters are validated to ensure they correspond to existing todo items
- The application handles invalid command syntax gracefully
- The application handles invalid parameter types gracefully

## Session Behavior
- All data is stored in memory only
- Data persists only during the current session
- All data is cleared when the application exits