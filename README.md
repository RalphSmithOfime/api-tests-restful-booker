# Restful Booker API Test Automation

Automated API tests for the [Restful Booker](https://restful-booker.herokuapp.com) API, covering authentication, full CRUD, schema validation, and negative cases. Written in Python with pytest and requests, plus a Postman collection for manual and exploratory testing. Tests run automatically on every push via GitHub Actions.

![API Tests](https://github.com/RalphSmithOfime/api-tests-restful-booker/actions/workflows/ci.yml/badge.svg)

## What this project demonstrates
- REST API testing with Python (pytest + requests)
- Authentication token handling
- Full lifecycle testing: create, read, update, delete
- Positive and negative cases (bad credentials, 404 on unknown id)
- Response schema / field validation
- A Postman collection with test scripts (`postman/`)
- Continuous Integration with GitHub Actions

## Test coverage
| Area | Scenarios |
|------|-----------|
| Health | `GET /ping` returns 201 |
| Auth | Valid login returns token; invalid login returns "Bad credentials" |
| Read | List bookings; get booking by id (schema); 404 for unknown id |
| CRUD | Create, read, update (auth), delete (auth), confirm deletion |

## Tech stack
Python, pytest, requests, Postman, GitHub Actions

## Project structure
```
tests/
  test_health.py
  test_auth.py
  test_booking_read.py
  test_booking_crud.py
conftest.py            # fixtures: base_url, warm-up, auth_token, sample_booking
pytest.ini
postman/
  Restful-Booker.postman_collection.json
.github/workflows/ci.yml
requirements.txt
```

## Running the tests locally
```bash
pip install -r requirements.txt
pytest
```

## Author
Ralph Smith Ofime — QA Engineer
[LinkedIn](https://www.linkedin.com/in/ralph-smith-ofime/) · [GitHub](https://github.com/RalphSmithOfime)
