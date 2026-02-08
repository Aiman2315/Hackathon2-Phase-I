# Quickstart Guide: Console-Based Todo Application

## Overview
This guide provides instructions for getting started with the console-based todo application, including how to run it and use its features.

## Prerequisites
- Python 3.x installed on your system
- Access to a terminal/console

## Running the Application
1. Navigate to the project root directory
2. Execute the application using Python:
   ```bash
   python src/main.py
   ```
3. The application will start and display a prompt for commands

## Available Commands
Once the application is running, you can use the following commands:

### Add a Todo
```
add "Title of the task" "Optional description of the task"
```
- Creates a new todo item with the specified title and description
- Title is required; description is optional
- The system will assign a unique ID to the new todo

### List All Todos
```
list
```
- Displays all existing todo items with their ID, title, description, and completion status

### Update a Todo
```
update <id> "New title" "Optional new description"
```
- Updates the specified todo item with new title and description
- Replace `<id>` with the actual ID of the todo item you want to update

### Mark Todo as Complete/Incomplete
```
complete <id>
```
- Toggles the completion status of the specified todo item
- Replace `<id>` with the actual ID of the todo item you want to mark

### Delete a Todo
```
delete <id>
```
- Removes the specified todo item from the list
- Replace `<id>` with the actual ID of the todo item you want to delete

### Exit the Application
```
exit
```
- Exits the application and terminates the session

## Example Session
```
> add "Buy groceries" "Get milk, bread, and eggs"
Added todo #1: Buy groceries

> add "Finish report" "Complete the quarterly report for work"
Added todo #2: Finish report

> list
1. [ ] Buy groceries - Get milk, bread, and eggs
2. [ ] Finish report - Complete the quarterly report for work

> complete 1
Marked todo #1 as complete

> list
1. [x] Buy groceries - Get milk, bread, and eggs
2. [ ] Finish report - Complete the quarterly report for work

> update 2 "Finish report" "Complete the quarterly report for work - URGENT"
Updated todo #2

> delete 1
Deleted todo #1

> list
2. [ ] Finish report - Complete the quarterly report for work - URGENT

> exit
Goodbye!
```

## Important Notes
- All data is stored in memory only and will be lost when the application exits
- The application validates inputs and provides clear error messages for invalid commands
- Unique IDs are auto-assigned and increment with each new todo
- Descriptions are optional when adding or updating todos