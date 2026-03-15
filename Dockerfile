FROM python:3.10

WORKDIR /app
COPY . /app

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# install playwright browsers + dependencies
RUN playwright install
RUN playwright install-deps

CMD ["pytest","-v","--html=reports/report.html","--self-contained-html"]