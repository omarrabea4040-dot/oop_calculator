# UML class diagram

## Mermaid

```mermaid
classDiagram
    class Operation {
        <<abstract>>
        +str symbol
        +execute(a float, b float) float*
    }
    class Add { +execute(a, b) float }
    class Subtract { +execute(a, b) float }
    class Multiply { +execute(a, b) float }
    class Divide { +execute(a, b) float }
    class Calculator {
        +int MAX_DIGITS$
        -dict _operations
        -str _entry
        -float _current_value
        -Operation _pending_operation
        -list _tokens
        -bool _typing
        -bool _finished
        -str _error
        +display str
        +expression str
        +has_error bool
        +press(key)
        +clear()
        +input_digit(digit)
        +input_decimal()
        +backspace()
        +set_operator(symbol)
        +equals()
        -_start_entry()
        -_apply(operand)
        -_format(value)$ str
    }
    class CalculatorGUI {
        -Tk _root
        -Calculator _calculator
        -Font _result_font
        -Label _expression
        -Label _result
        -_build_display()
        -_build_buttons()
        -_on_key(event)
        -_handle(key)
        -_refresh()
        -_fit_result()
    }
    class Main { <<module>> +main() }

    Operation <|-- Add
    Operation <|-- Subtract
    Operation <|-- Multiply
    Operation <|-- Divide
    Calculator *-- "4" Operation : owns
    CalculatorGUI --> "1" Calculator : uses
    Main ..> CalculatorGUI : creates
    Main ..> Calculator : creates
```

## Text diagram

```text
+---------------+ creates  +----------------------------+
| Main (module) |--------->| CalculatorGUI              |
| + main()      |          | - _root, _calculator       |
+---------------+          | - _expression, _result     |
        |                  | - _result_font             |
        | creates          | - _build_display/buttons() |
        |                  | - _on_key(), _handle()     |
        |                  | - _refresh(), _fit_result()|
        |                  +----------------------------+
        |                               | uses (1)
        v                               v
+-------------------------------------------------------+
| Calculator                                            |
| + MAX_DIGITS                                          |
| - _operations, _entry, _current_value                 |
| - _pending_operation, _tokens                         |
| - _typing, _finished, _error                          |
| + display, expression, has_error                      |
| + press(), clear(), input_digit(), input_decimal()    |
| + backspace(), set_operator(), equals()               |
| - _start_entry(), _apply(), _format()                 |
+-------------------------------------------------------+
                        <*> owns 4
                         v
          +------------------------------+
          | <<abstract>> Operation       |
          | + symbol                     |
          | + execute(a, b): float       |
          +------------------------------+
                         ^  (inheritance)
        +-----------+----+------+------------+
        |           |           |            |
     +-----+   +----------+  +----------+  +--------+
     | Add |   | Subtract |  | Multiply |  | Divide |
     +-----+   +----------+  +----------+  +--------+
     Each subclass overrides execute(a, b).
```
