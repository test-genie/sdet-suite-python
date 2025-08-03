.PHONY: install test test-api test-ui clean report

install:
	pip install -r requirements.txt

test:
	pytest --html=reports/report.html --self-contained-html

test-api:
	pytest tests/test_user_api.py --html=reports/api-report.html --self-contained-html

test-ui:
	pytest tests/test_login_ui.py --html=reports/ui-report.html --self-contained-html

clean:
	rm -rf __pycache__ .pytest_cache .coverage reports/

report:
	open reports/report.html