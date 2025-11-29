# Fullstack-Flask-Vue-Redis-Celer-Project
# vehicle-parkin-app
This is a full-stack project using Flask for the backend and Vue.js for the frontend.


## How to Run

- Clone the repository.
  
  ```shell
  git clone https://github.com/22f1001220/vehicle-parking-app
  ```

- Run redis in a new terminal.

    ```shell
    redis-server
    ```

    > To check if the instance is running properly
    > redis-cli ping
    > redis-cli -d 0
    > keys *

- Setup the Celery workers ( for tasks ) & beat ( for schedule jobs )
  ```shell
  celery -A app.celery_app worker --loglevel=info
  ```

  ```shell
  celery -A app.celery_app beat --loglevel=info
  ```
    
- Run the Backend:

  ```shell
  python3 app.py
  ```

- Run the frontend:

  cd frontend/

  ```shell
  # to install required node_module files

  npm install
  ```

  ```shell
  npm run dev
  ```

"""## Screenshots
- Please refer to the working demo-images from [**here**](#).
  
User                  |  Admin
:-------------------------:|:-------------------------:
![](#)  |  ![](#)
![](#)  |  ![](#)
![](#)  |  ![](#)
![](#)  |  """

<br/>
