These are the initial things to be done for setup on pi

sudo apt install -y python3-pip python3-venv git
mkdir ~/sen55_appwrite && cd ~/sen55_appwrite
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install sensirion_i2c_driver sensirion_i2c_sen5x appwrite python-dotenv

