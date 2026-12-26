# Settlers_Of_Catan

This repository includes extensive code for an application related to the game "Settlers of Catan: Cities & Knights", involving both front end and back end components. The back end part includes various components such as database interactions, game state management, artificial intelligence based gameplay with Monte Carlo Tree Search, and training data generation. The front end is focused on displaying the game layout with interactive elements for players to play the game online.

To start the back end,

1. Install Visual Studio Community 2026 18.13.2.

2. Install NVIDIA CUDA Toolkit 13.5.1 (https://developer.nvidia.com/cuda-downloads?target_os=Windows&target_arch=x86_64&target_version=11&target_type=exe_local) and cuDNN 9.29.0 (https://developer.nvidia.com/cudnn-downloads?target_os=Windows&target_arch=x86_64&target_version=11&target_type=exe_local).

3. Download the Windows (x86, 64-bit), MSI Installer for MySQL Community Server 26.10.0.1 Innovation from https://dev.mysql.com/downloads/mysql/ .

4. Install MySQL with setup type Typical.

5. Run MySQL 9.2 Configurator.

6. Specify a MySQL Root Password (e.g., "password").

7. Execute configuration.

8. Create `cud_database/settings.py` based on `cud_database/settings_template.py`.

9. Install Python 3.14.

10. Change directory to root.

11. Create a virtual environment using `python -m venv env`.

12. Activate the environment using `source env/Scripts/activate`.

13. Run `python -m pip install --upgrade pip`.

14. TODO: Create `requirements.txt` to install `pymysql` and `pydantic_settings`.

15. Run `python cud_database/set_up_or_tear_down_game_database --set_up`.

16. Run `python generate_board_geometry/generate_board_geometry.py`.

17. Install [Asio 1.40.0](https://think-async.com/Asio/Download.html).
    
18. Install [Crow 1.3.5](https://github.com/CrowCpp/Crow).

19. Install [Windows (x86, 64-bit), ZIP Archive Debug Binaries for MySQL Connector 26.10.0](https://dev.mysql.com/downloads/connector/cpp/).

20. Install [libtorch 2.16.0 for Windows, C++/Java, and CUDA 13.5](https://pytorch.org/get-started/locally/).

21. Install [stb_image_write.h](https://github.com/nothings/stb/blob/master/stb_image_write.h).

22. Clean, build, and debug back end in Visual Studio.

To start the front end,

1. Download Node.js v22.14.0 from https://nodejs.org/en .

2. Install Node.js.

3. Run `cd front_end`.

4. Run `npm install`.

5. Run `npm run dev`.
