# Data Model: Console Todo Application

## Task Entity

### Fields
- **id**: Sequential integer identifier (int, required, auto-generated)
- **title**: Task description (str, required, 1-200 characters)
- **description**: Extended task details (str, optional, max 1000 characters)
- **completed**: Completion status (bool, default False)
- **created_at**: Creation timestamp (datetime, auto-generated, ISO 8601 format)

### Validation Rules
- **title**: Must be 1-200 characters (inclusive)
- **description**: If provided, must be 1-1000 characters (inclusive)
- **id**: Auto-incremented from 1 for each new task
- **completed**: Boolean value, defaults to False
- **created_at**: Set to current time when task is created

### State Transitions
```
Initial State: completed = False
     ↓ (mark_complete())
Completed State: completed = True
     ↓ (mark_incomplete())
Initial State: completed = False
```

### Lifecycle
1. **Creation**: Task is instantiated with title, optional description, id auto-assigned, completed=False, created_at set to now
2. **Update**: Title/description can be modified, but not id or created_at
3. **Completion**: completed status can be toggled between True/False
4. **Deletion**: Task is removed from storage

### Relationships
- No relationships with other entities (standalone task item)