import streamlit as st
from abc import ABC, abstractmethod


class Person(ABC):
    """
    Abstract base class representing a person.
    """

    def __init__(self, name, age, weight, height):
        """
        Initializes a new instance of the Person class.
        """
        self.name = name
        self.age = age
        self._weight = weight
        self._height = height

    @property
    def weight(self):
        """
        Gets the weight of the person.

        Returns:
            float: The weight of the person.
        """
        return self._weight

    @weight.setter
    def weight(self, value):
        """
        Sets the weight of the person.

        Raises:
            ValueError: If the weight is negative.
        """
        if value < 0:
            raise ValueError("Weight cannot be negative")
        self._weight = value

    @property
    def height(self):
        """
        Gets the height of the person.
        """
        return self._height

    @height.setter
    def height(self, value):
        """
        Sets the height of the person.

        Raises:
            ValueError: If the height is negative.
        """
        if value < 0:
            raise ValueError("Height cannot be negative")
        self._height = value

    @abstractmethod
    def calculate_bmi(self):
        """
        Calculates the BMI of the person.
        """
        pass


class Adult(Person):
    def calculate_bmi(self):
        height_m = self.height / 100
        return round(self.weight / (height_m ** 2), 2)


# Streamlit UI

st.title("BMI Calculator")

name = st.text_input("Name:")
age = st.number_input("Age:", min_value=0, max_value=120, value=25)
weight = st.number_input("Weight (kg):", min_value=0.0, value=70.0)
height = st.number_input("Height (cm):", min_value=0.0, value=170.0)

if st.button("Calculate BMI"):
    try:
        person = Adult(name, age, weight, height)
        bmi = person.calculate_bmi()
        st.success(f"{name}'s BMI is: {bmi}")

        if bmi < 18.5:
            st.info("Underweight")
        elif 18.5 <= bmi < 24.9:
            st.success("Normal weight")
        elif 25 <= bmi < 29.9:
            st.warning("Overweight")
        else:
            st.error("Obese")

    except ValueError as e:
        st.error(str(e))
