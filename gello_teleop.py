import numpy as np

from gello.listener import GelloListener


def main():

    gello_listener = GelloListener(gello_port='/dev/ttyUSB0')
    gello_listener.start()

    while True:
        command_joints = gello_listener.get()
        if command_joints is not None:
            action = np.array(command_joints, dtype=np.float32).reshape(-1)  # (8,) array of joint (7,) + gripper (1,) command
            assert action.shape == (8,), f"Expected action shape (8,), got {action.shape}"

            ### TODO send action to robot ###
            print(f"Action: {action.tolist()}")


if __name__ == '__main__':
    main()
