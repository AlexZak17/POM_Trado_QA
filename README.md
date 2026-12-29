# POM Trado QA

Automated end-to-end and API tests for [Trado QA](https://qa.trado.co.il), organized with the Page Object Model pattern. The suite covers search, authentication, registration, products, checkout, and API status behavior.

## Technology

- Python 3.10+
- Selenium 4
- Pytest
- Allure Pytest
- Requests
- PyMongo

## Project layout

```text
.
├── Services/
│   ├── constractors/       # Selenium locators
│   ├── pages/              # Page Object actions
│   └── utilities/          # Chrome setup and MongoDB integration
├── tests/                  # Pytest test modules
├── reports/                # Generated Allure result files
├── pytest.ini              # Pytest and Allure configuration
├── requirements.txt        # Python dependencies
└── .env.example            # Supported environment variables
```

## Prerequisites

- Google Chrome or Chromium
- Python 3.10 or newer
- Network access to `https://qa.trado.co.il`
- MongoDB access only for login tests that retrieve an SMS code

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Configuration

Copy `.env.example` to `.env` and set local values. Environment variables are loaded by the test process or shell:

| Variable | Required | Default | Purpose |
|---|---:|---|---|
| `TRADO_BASE_URL` | No | `https://qa.trado.co.il/` | Application under test |
| `HEADLESS` | No | `false` | Run Chrome in headless mode |
| `PAGE_LOAD_TIMEOUT` | No | `30` | Browser page-load timeout in seconds |
| `TRADO_MONGO_USER` | Login only | - | MongoDB username |
| `TRADO_MONGO_PASSWORD` | Login only | - | MongoDB password |
| `TRADO_MONGO_DB` | Login only | `trado_qa` | MongoDB database name |
| `TRADO_MONGO_HOST` | Login only | `cluster0.qnr3p.mongodb.net` | MongoDB host |
| `TRADO_MONGO_URI` | Login only | - | Optional complete MongoDB URI |
| `TRADO_TEST_USER_ID` | Login only | Test user document ID | MongoDB user document ID |

Never commit real credentials or `.env` files.

## Running tests

Run the complete suite:

```bash
pytest
```

Run a test module:

```bash
pytest tests/test_home_page.py
```

Run with Chrome in headless mode:

```bash
HEADLESS=true pytest
```

For the same suite on Windows PowerShell:

```powershell
$env:HEADLESS="true"
pytest
```

Allure result files are written to `reports/`.

## Viewing Allure reports

Install Allure Commandline separately, then generate and open the report:

```bash
allure generate reports --clean -o allure-report
allure open allure-report
```

## Test coverage

| Area | Examples |
|---|---|
| Home page | Search, logo navigation, guest access, sales section |
| Registration | Valid/invalid registration, terms, social providers |
| Login | Valid/invalid phone, SMS code, logout, remember-me |
| Products | Add to cart and product details |
| Checkout | Payment card form and submission |
| API | Filter and HTTP method behavior |

## Writing tests

- Put locators in `Services/constractors/`.
- Put browser interactions in `Services/pages/`.
- Keep assertions and test data in `tests/`.
- Prefer explicit WebDriver waits over fixed `sleep()` calls.
- Use environment variables for credentials and environment-specific values.

## Documentation and project artifacts

- [Project diagrams](https://drive.google.com/file/d/1CWhfRsGTiGZJJn4aRAgz8kmh1RI0anxb/view?usp=sharing)
- [Traceability matrix](https://docs.google.com/spreadsheets/d/10X5cywh2_mO8DmmjDsy96YCS0cN96dYFqGuPOpp4dcY/edit?usp=sharing)
- [Project presentation](https://www.canva.com/design/DAFd1vkclkQ/Bu6xYcDpaKOF0sJm9raj8w/edit?)

External document access depends on the sharing permissions configured by the document owners.
