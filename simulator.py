import math
import numpy as np


def cis(theta):
    """cis - Cosine, i, Sine
    Returns the complex number cos(theta) + i*sin(theta),
    which, when multiplied by a complex number,
    rotates it by theta radians in the complex plane.
    """
    return math.cos(theta) + 1j * math.sin(theta)


class Gates:
    I = np.array([[1, 0], [0, 1]])  # Identity gate
    X = np.array([[0, 1], [1, 0]])  # NOT gate
    Y = np.array([[0, -1j], [1j, 0]])  # Bit and phase flip
    Z = np.array([[1, 0], [0, -1]])  # Phase flip
    H = (1 / math.sqrt(2)) * np.array([[1, 1], [1, -1]])  # Hadamard gate
    Rz = lambda theta: np.array(
        [[math.cos(theta / 2) - 1j * math.sin(theta / 2), 0],
         [0, cis(theta / 2)]]
    )  # Rz gate

    # Need to double check the phase matrix. Not sure cis(phi) is correct. Might need to be cos(phi) + i*sin(theta). Not sure how to represent that.
    P = lambda phi: np.array([[1, 0], [0, cis(phi)]])  # Phase gate


class Qubit:
    def __init__(self):
        self.state = self.init_state()

    """ Initialize the qubit to the |0> state """

    def init_state(self):
        self.state = [1, 0]  # |0> state

    def set_state(self, amplitude0, amplitude1):
        sum_of_square_amplitudes = amplitude0**2 + amplitude1**2

        assert math.isclose(
            sum_of_square_amplitudes, 1.0
        ), "The sum of the squares of the amplitudes of the state must be 1"

        self.state = [amplitude0, amplitude1]

    def X(self):
        """X gate - NOT gate"""
        self.state = [self.state[1], self.state[0]]

    def Y(self):
        """Y gate - Bit and phase flip"""
        self.state = [-self.state[1] * 1j, self.state[0] * 1j]

    def Z(self):
        """Z gate - Phase flip"""
        self.state = [self.state[0], -self.state[1]]

    def phase(self, phi):
        """Phase gate - Rotates the phase of the |1> state by phi radians"""
        self.state = [self.state[0], self.state[1] * cis(phi)]

    def P(self, phi):
        """Shorthand for self.phase(phi)"""
        self.phase(phi)

    def hadamard(self):
        """Hadamard gate - Creates superposition"""
        a0 = (self.state[0] + self.state[1]) / math.sqrt(2)
        a1 = (self.state[0] - self.state[1]) / math.sqrt(2)
        self.state = [a0, a1]

    def H(self):
        """Shorthand for self.hadamard()"""
        self.hadamard()

    def Rz(self, theta):
        """Rz gate - Rotates the qubit around the Z axis by theta radians"""
        self.state = [
            self.state[0] * cis(-theta / 2),
            self.state[1] * cis(theta / 2),
        ]

    def __str__(self):
        return f"Qubit state: {self.state}"

    def __repr__(self):
        return self.__str__()
