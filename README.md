# CSV to JSON Converter

A simple, fast command-line utility written in Python to convert data from a CSV file into a structured JSON format. This script uses only Python's standard libraries.

## 🚀 Features

-   Converts any valid CSV file into a JSON array of objects.
-   Uses the CSV header row as keys for the JSON objects.
-   Handles file I/O safely.
-   Provides clear success and error messages.

## ⚙️ Usage

To use the script, run it from your terminal and provide the input CSV file path and the desired output JSON file path as arguments.

```bash
python converter.py <path_to_input_csv> <path_to_output_json>
```

Example



Given the following data.csv:

```
id,name,email

1,Alice Johnson,alice.j@example.com

2,Bob Williams,bob.w@example.com

3,Charlie Brown,charlie.b@example.com
```


Run the command:
```
python converter.py data.csv output.json
```
This will produce an output.json file with the following content:

JSON
```
[
    {
        "id": "1",
        "name": "Alice Johnson",
        "email": "alice.j@example.com"
    },
    {
        "id": "2",
        "name": "Bob Williams",
        "email": "bob.w@example.com"
    },
    {
        "id": "3",
        "name": "Charlie Brown",
        "email": "charlie.b@example.com"
    }
]
```
---