# Python Foundations for PyTorch

## Purpose

This repository documents a focused Python learning track designed to build the language foundations required for learning and working deeply with **PyTorch**.

The objective is not to master every corner of Python or become a Python language specialist. The objective is to become sufficiently strong in the parts of Python that matter when building neural networks, understanding tensor behaviour, writing training pipelines, debugging programs, and working with GPU-backed workloads.

Python is the foundation for PyTorch in the same way that C++ is the foundation for CUDA in this learning journey.

This track follows the **80/20 principle**: prioritise concepts with high practical value for PyTorch and general technical problem-solving, while deliberately avoiding topics that do not contribute meaningfully to the immediate goal.

## Why Python Before PyTorch?

PyTorch is a Python-first deep learning framework. Learning its APIs without understanding the language underneath can make important behaviour difficult to reason about.

A strong Python foundation will help with:

- Understanding objects, references, mutation, and memory behaviour when working with tensors.
- Understanding classes, inheritance, and special methods used by `torch.nn.Module` and other PyTorch abstractions.
- Writing reusable model components, training logic, and utility functions.
- Understanding iterators and generators used in data pipelines and `DataLoader`.
- Managing resources and execution contexts, including `torch.no_grad()` and `torch.inference_mode()`.
- Structuring, testing, debugging, and profiling Python-based ML projects.
- Understanding concurrency and multiprocessing concepts relevant to data loading and application execution.

The goal is to make the language itself familiar enough that the main learning effort can go into PyTorch, deep learning, and GPU execution.

## Learning Scope

The track is divided into two parts, using the selected chapters from the following courses:

- **Python Foundations — Basic to Advanced**
- **Python Advanced to Production**

Only topics relevant to the PyTorch preparation goal are included. Basic syntax and programming constructs are assumed to be familiar and will only be revisited when needed.

---

## Part 1 — Python Foundations: Basic to Intermediate

### 1. Data Structures and Collections

Study Python's core collection types beyond basic syntax:

- Lists, tuples, sets, and dictionaries.
- Nested data structures and collection selection.
- Mutability and collection behaviour.
- Comprehensions.
- Unpacking and useful built-in functions.
- Essential tools from `collections` and `itertools`.

**Why this matters:** PyTorch code frequently works with structured data, batches, configurations, model parameters, and collections of tensors. Knowing how to choose and manipulate Python collections makes this code easier to write and understand.

### 2. Functions and Argument Handling

Study:

- Function design, parameters, and return values.
- Variable arguments with `*args` and `**kwargs`.
- Argument unpacking.
- Reusable function design.

**Why this matters:** PyTorch APIs and model code make extensive use of functions and flexible arguments. A good understanding of argument handling helps when using framework APIs and designing reusable components.

### 3. Files, Exceptions, and Project Environments

Study:

- File and path handling.
- Bytes, encodings, and Unicode at a practical level.
- Exception handling.
- Modules, packages, and imports.
- Virtual environments and dependency management with `pip` or `uv`.

**Why this matters:** PyTorch projects need organised code, reliable environments, data and configuration handling, and useful error reporting. These topics provide the practical foundation for maintaining such projects.

### 4. Object-Oriented Programming

Study:

- Classes and objects.
- Instance and class attributes.
- Encapsulation, methods, and properties.
- Class methods and static methods.
- Inheritance and `super()`.
- Polymorphism and duck typing.
- Abstract base classes and interfaces.
- Composition and object design.

**Why this matters:** PyTorch's model-building interface is strongly based on object-oriented programming. Understanding these concepts is essential for working confidently with `torch.nn.Module`, custom layers, and model architectures.

### 5. Pythonic Programming Practices

Study:

- Common Python idioms.
- Useful collection and iteration tools.
- Writing readable and maintainable Python code.

**Why this matters:** Reading real PyTorch code requires familiarity with idiomatic Python, not just knowledge of syntax.

---

## Part 2 — Python Advanced to Production

### 6. Iterators and Generators

Study:

- Iterables and iterators.
- The iteration protocol.
- Custom iterators.
- Generator functions and `yield`.
- Generator expressions.
- Lazy evaluation and lazy pipelines.

**Why this matters:** Iteration is central to data processing. These concepts help explain how datasets and data-loading pipelines work, including the iteration behaviour behind PyTorch's `DataLoader`.

### 7. Scope, Closures, and Decorators

Study:

- Python scope and the LEGB rule.
- Closures and `nonlocal`.
- First-class and higher-order functions.
- Decorators and their practical use.
- Functional programming tools.

**Why this matters:** These concepts make it easier to understand reusable wrappers, framework utilities, callbacks, and more advanced Python code found in libraries.

### 8. Context Managers and the Python Data Model

Study:

- Context managers and the `with` statement.
- `__enter__` and `__exit__`.
- Dunder methods and Python's data model.
- Dataclasses and enums.
- Important object behaviour and special methods.

**Why this matters:** Context managers are used in PyTorch for controlled execution modes such as `torch.no_grad()` and `torch.inference_mode()`. Understanding the data model also helps explain how Python objects and framework abstractions behave.

### 9. Type Hints and Static Typing

Study:

- Type annotations.
- Generic types.
- `Protocol`.
- Static type checking and the role of tools such as mypy.

**Why this matters:** Type hints improve clarity and maintainability when writing larger model, training, and utility codebases. The aim is practical familiarity, not advanced type-system mastery.

### 10. Error Handling, Testing, and Debugging

Study:

- Advanced exception handling.
- Logging.
- Testing with pytest.
- Fixtures and parametrisation at a basic level.
- Mocking and testing side effects at a basic level.
- Debugging techniques.

**Why this matters:** Model and training code can fail in subtle ways. Testing, logging, and debugging skills help identify problems and make experiments more reliable.

### 11. Concurrency and Asynchronous Execution

Study:

- Threads and the Global Interpreter Lock (GIL).
- Processes and executors.
- `async` and `await`.
- Practical asyncio fundamentals.

**Why this matters:** PyTorch workloads may involve data-loading workers, CPU-side preprocessing, and other concurrent operations. Understanding the difference between threads, processes, and asynchronous execution provides useful context. Deep concurrency expertise is not required at this stage.

### 12. Python Memory Model and Execution

Study:

- Python's memory model.
- Object references and object lifetime.
- Garbage collection concepts.
- Algorithmic complexity in practice.
- Profiling and performance measurement.
- How CPython executes Python code.
- Descriptors and metaclasses at a conceptual level.

**Why this matters:** Understanding memory and execution behaviour helps when reasoning about object lifetime, performance, and memory usage around tensors and models. CPython internals, descriptors, and metaclasses are for conceptual familiarity only; implementation-level mastery is outside this track's scope.

---

## Practical Learning Principles

This track is intended to be learned through implementation, not passive video consumption.

- Use the selected course chapters as the primary teaching resource.
- Write small programs while studying each important concept.
- Reproduce examples independently instead of copying them.
- Focus on understanding behaviour and being able to explain why it happens.
- Avoid spending excessive time on advanced language features that are not relevant to PyTorch.
- Do not add unrelated libraries or frameworks to this track.

The goal is not to complete every chapter or collect notes. The goal is to gain working familiarity with the concepts and use them independently.

## Explicitly Out of Scope

The following are intentionally excluded from this preparation track:

- Relearning basic syntax, loops, and conditionals in depth.
- Pandas, Matplotlib, and visualisation libraries.
- A separate NumPy learning track.
- Scikit-learn and other machine-learning libraries.
- Database development and SQLite.
- HTTP, API development, and FastAPI.
- CLI and operating-system automation projects.
- Docker, deployment, and package publishing.
- Deep metaclass, descriptor, or CPython implementation work.
- Advanced asynchronous architecture and advanced design patterns.

Some of these topics may be useful later, but they are not prerequisites that should delay the move to PyTorch.

## Transition to PyTorch

Once the selected Python topics are understood and can be applied independently, the next stage is PyTorch.

The immediate PyTorch learning path will cover:

1. Tensor creation, types, dimensions, and shapes.
2. Indexing, slicing, broadcasting, and tensor operations.
3. Tensor storage, strides, views, and memory layout.
4. Autograd and computational graphs.
5. Neural network building blocks and `torch.nn.Module`.
6. Custom models, loss functions, and optimisers.
7. Training loops and backpropagation.
8. Datasets and `DataLoader`.
9. CPU and GPU execution.
10. CUDA tensors, memory transfers, and synchronisation.
11. Profiling, mixed precision, and performance optimisation.

FastAPI will be taken up after the Python-to-PyTorch foundation has been established.

## Guiding Principle

**Learn enough Python to understand PyTorch deeply. Do not turn Python mastery into a separate destination.**

The purpose of this repository is to build the language foundation, close the important gaps, and move forward to PyTorch without unnecessary detours.
