
import time


class DrowsinessLogic:

    def __init__(self, threshold=2.0):

        self.threshold = threshold
        self.closed_start_time = None
        self.is_drowsy = False

    def check_drowsiness(self, left_eye, right_eye):

        current_time = time.time()

        if left_eye == "Closed" and right_eye == "Closed":

            if self.closed_start_time is None:
                self.closed_start_time = current_time

            elapsed_time = current_time - self.closed_start_time

            if elapsed_time >= self.threshold:
                self.is_drowsy = True

        else:

            self.closed_start_time = None
            self.is_drowsy = False

        return self.is_drowsy

    def reset(self):

        self.closed_start_time = None
        self.is_drowsy = False
