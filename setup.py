from setuptools import find_packages, setup

with open("requirements.txt") as f:
	install_requires = [line.strip() for line in f if line.strip() and not line.startswith("#")]

from ar_report import __version__ as version

setup(
	name="ar_report",
	version=version,
	description="Accounts Receivable report with From/To date filters",
	author="Hafees Kazhunkil",
	author_email="admin@example.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires,
)
