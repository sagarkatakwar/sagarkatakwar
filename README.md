# Sagar Katakwar

I write code for small sensors and for the messy data they send back.

### Currently building

- [**college-bus-tracker**](https://github.com/sagarkatakwar/college-bus-tracker): next I'm recording real bus rides, to replace the simulated tests with measured ones.
- Currently working on a bridge health monitoring project.

### Code worth reading

- [**position_filter.dart**](https://github.com/sagarkatakwar/college-bus-tracker/blob/main/lib/services/position_filter.dart) treats a moving bus as one distance along a road, so two numbers are enough to track it.
- [**test_forecast.py**](https://github.com/sagarkatakwar/london-weather-prediction/blob/main/tests/test_forecast.py) changes all the future weather and fails if any model input moves, which catches data leaks.
- [**simulator.js** (lab)](https://github.com/sagarkatakwar/lab-temperature-monitor/blob/main/src/simulator.js) uses two thresholds instead of one, so sensor noise can't trigger the alarm twice.
- [**simulator.js** (soil)](https://github.com/sagarkatakwar/soil-light-monitor/blob/main/src/simulator.js) fakes a cloud API, with spikes and missing readings, so a dashboard can be tested with no hardware.

**Tools:** Python, scikit-learn, Dart and Flutter, JavaScript, C, ESP32

[Portfolio](https://sagarkatakwar.github.io) · [LinkedIn](https://www.linkedin.com/in/sagarkatakwar) · [Email](mailto:sagarskatakwar@gmail.com)
