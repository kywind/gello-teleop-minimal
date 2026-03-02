# Gello-Teleop-Minimal

A minimal example to interact with GELLO. 

## Install

Install Dynamixel SDK:
```
git clone git@github.com:ROBOTIS-GIT/DynamixelSDK.git
cd DynamixelSDK/python
pip install .
```

Activate the gello, make sure it is connected:
```
ls /dev/ttyUSB*
```
You should see "/dev/ttyUSB0" as the output.

Make sure you are in the dialout group:
```
groups
```
You should see "dialout" appearing in the outputs. If not:

```
sudo usermod -aG dialout <your_account_id>
# then logout and re-login all your user sessions, or simply reboot
```

## Run

Run the demo to see GELLO joint positions printed out in real time:
```
python gello_teleop.py
```

Integrate the script to replace position commands (potentially with some smoothing) in any control command generating loop (e.g. replacing the policy network) to achieve robot control.
