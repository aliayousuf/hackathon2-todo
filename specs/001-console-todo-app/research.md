# Research: Console Todo Application

## Technical Decisions

### 1. Task Model Implementation
- **Decision**: Use Python dataclass for Task model
- **Rationale**: Dataclasses provide clean, readable code with automatic generation of special methods like __init__, __repr__, etc. They support type hints and are perfect for simple data containers like tasks.
- **Alternatives considered**:
  - Regular class with manual __init__ (more verbose)
  - NamedTuple (immutable, but we need to update completion status)
  - TypedDict (no methods, less suitable for domain objects)

### 2. Storage Strategy
- **Decision**: List-based in-memory storage in TaskManager
- **Rationale**: Matches requirement for in-memory storage. Using a list allows for sequential ID generation and simple CRUD operations. TaskManager class provides clean abstraction layer.
- **Alternatives considered**:
  - Dictionary with ID as key (more complex for sequential ID generation)
  - Set (doesn't maintain order, no indexing)
  - Global variable (violates encapsulation)

### 3. Validation Strategy
- **Decision**: Validation at UI boundary with exceptions from manager
- **Rationale**: Keep business logic validation in manager, with UI layer handling user input validation. Manager raises ValueError for invalid inputs, UI catches and displays friendly messages.
- **Alternatives considered**:
  - Validation in main loop (mixes concerns)
  - Separate validation module (over-engineering for this scope)

### 4. User Interface
- **Decision**: While loop with numbered menu for console interface
- **Rationale**: Simple, clear interface that matches the specification requirement for numbered menu options. Easy to implement and understand.
- **Alternatives considered**:
  - Function-based menu system (more complex flow)
  - Third-party CLI frameworks like click (overkill for simple menu)
  - Class-based UI manager (unnecessary complexity)

### 5. Error Handling
- **Decision**: KeyboardInterrupt handling for Ctrl+C
- **Rationale**: Required by specification to handle unexpected termination gracefully with appropriate warnings about non-persistence.
- **Alternatives considered**:
  - No special handling (poor UX)
  - Try/except around entire main loop (too broad)

### 6. Testing Framework
- **Decision**: pytest with fixtures for TDD
- **Rationale**: Aligns with constitution requirement for TDD. Pytest is the standard Python testing framework, with good fixture support for setting up test data.
- **Alternatives considered**:
  - unittest (more verbose, less pythonic)
  - doctest (not suitable for complex logic testing)