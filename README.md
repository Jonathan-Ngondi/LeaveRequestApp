This is a simple Django App with BASIC Create Read an Update Functionality

To run the application pull the repo into a local folder with:

```
git clone https://github.com/Jonathan-Ngondi/LeaveRequestApp.git
```

Make sure to download Python as it will be required to run this application.

With Python installed, run the following command to create a virtual environment, for the application's dependencies:
```
python -m venv <your_environment_name>
```

To activate your virtual-environment run:
```
source <your_environment_name>/bin/activate
```

Install the project's required dependencies with:
```
pip install -r requirements.txt
```

Next run the following command to create an admin superuser for the application:
```
python manage.py createsuperuser
```
while the application is running, navigate to the Admin panel (http://localhost/admin) to create some 'Employee' objects for the Leave Request Application to pull data from.

To run the application use the following command:
```
python manage.py runserver
```