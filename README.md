
# ETL Python: Extract, Transform, and Load Web Tables

This project is an ETL (Extract, Transform, Load) pipeline developed in Python. It extracts tables from web pages using a provided URL, transforms the data into a Polars DataFrame and loads the result into CSV files.

## Features
- **Extraction**: Receives a web page URL and extracts HTML tables using BeautifulSoup.
- **Transformation**: Converts the extracted tables into DataFrames using the Polars library, handling missing data and structuring according to the headers.
- **Load**: Saves the DataFrames as CSV files, using a semicolon (`;`) as the separator.

## How to Use

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lucasformaggine/etl-python
   cd etl-python
   ```

2. **Install dependencies:**
   This project uses Poetry for dependency management. Install Poetry if needed:
   ```bash
   pip install poetry
   ```
   Then, install the project dependencies:
   ```bash
   poetry install
   ```

3. **Run the ETL:**
   Pass the desired URL as a parameter to the main script:
   ```bash
   poetry run python -m app https://pt.wikipedia.org/wiki/Python
   ```
   The CSV file(s) will be generated in the project folder, using `;` as the separator.

## Project Structure
- `methods/extract.py`: `Extractor` class for extracting HTML tables.
- `methods/transform.py`: `Transformer` class for transforming tables into Polars DataFrames.
- `methods/load.py`: `Loader` class for saving DataFrames as CSV files.

All classes have static methods for ease of use.

## Libraries Used
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/): HTML data extraction.
- [Polars](https://www.pola.rs/): Efficient DataFrame manipulation.

## Notes
- The separator for generated CSV files is `;` (semicolon).
- The project handles missing data by filling with `None`.

---

**Note:** This project was developed as part of the Udemy course ["Introdução a Engenharia de Dados - Curso completo de Engenharia de Dados"](https://www.udemy.com/course/introducao-a-engenharia-de-dados-b/learn/lecture/43489024).