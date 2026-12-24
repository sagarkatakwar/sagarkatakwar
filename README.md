<picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" width="100%" alt="Sagar Katakwar, drawn as circuit-board tracks. A sensor signal runs under the letters into a small neural network, which lights up."></picture>

I'm an **MS by Research student in ECE at IIIT Hyderabad**, working on computer vision, sensor fusion and IoT. I build sensor hardware and the software that makes sense of its data. My BTech was in Industrial IoT.

<a href="https://sagarkatakwar.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-portfolio-dark.svg"><img src="assets/button-portfolio-light.svg" height="40" alt="Portfolio"></picture></a> <a href="https://www.linkedin.com/in/sagarkatakwar"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-linkedin-dark.svg"><img src="assets/button-linkedin-light.svg" height="40" alt="LinkedIn"></picture></a>

## Research

Currently working on a bridge health monitoring project.

I started at SPCRC, IIIT Hyderabad as a research intern in 2024, and I'm now an MS student there. I have also worked on a digital twin for water motors, with PCB-based sensor nodes for predictive maintenance.

## Projects

<a href="https://sagarkatakwar.github.io/college-bus-tracker/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-bus-dark.svg"><img src="assets/tile-bus-light.svg" width="400" alt="Bus tracker: open live demo"></picture></a> <a href="https://sagarkatakwar.github.io/london-weather-prediction/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-weather-dark.svg"><img src="assets/tile-weather-light.svg" width="400" alt="Weather forecast: view results"></picture></a> <a href="https://sagarkatakwar.github.io/lab-temperature-monitor/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-lab-dark.svg"><img src="assets/tile-lab-light.svg" width="400" alt="Lab temperature: open live demo"></picture></a> <a href="https://sagarkatakwar.github.io/soil-light-monitor/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-soil-dark.svg"><img src="assets/tile-soil-light.svg" width="400" alt="Soil and light: open live demo"></picture></a>

Open a project below to see how it works.

<details>
<summary><b>College bus tracker</b>: GPS hardware on a bus, and an app that shows where it is</summary>
<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/steps-bus-dark.svg"><img src="assets/steps-bus-light.svg" width="640" alt="Four steps: GPS finds the bus, an ESP32 sends the position over the mobile network, a Kalman filter fills the gaps when GPS drops, and the phone app shows the bus and its arrival time."></picture>

The old app kept showing the last point whenever the bus lost GPS. Now a small filter keeps it moving along the road for up to five minutes and shows how unsure it is. I've only tested that on simulated rides so far, and real ones are next.

**Built with:** ESP32, NEO-6M GPS, SIM800L GSM, Supabase, Flutter

The hardware is no longer connected, so the demo drives a simulated bus along the real 27 km route.

<a href="https://sagarkatakwar.github.io/college-bus-tracker/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-demo-dark.svg"><img src="assets/button-demo-light.svg" height="40" alt="Open live demo"></picture></a> <a href="https://github.com/sagarkatakwar/college-bus-tracker"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-code-dark.svg"><img src="assets/button-code-light.svg" height="40" alt="View code"></picture></a>

</details>

<details>
<summary><b>London temperature forecast</b>: how far ahead can a small model be trusted?</summary>
<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/steps-weather-dark.svg"><img src="assets/steps-weather-light.svg" width="640" alt="Four steps: collect 10 years of hourly weather, work out how unusual it is now, train one small model for each time ahead, and test on two years the models never saw."></picture>

Almost three days. For tomorrow it is off by 1.71 °C on average, against 1.87 °C for the best simple rule I tried. After about three days the lead is too small to trust.

**Built with:** Python, pandas, scikit-learn

It grew out of a team hackathon project. The first version had a data leak, and the repo explains how I found and fixed it.

<a href="https://sagarkatakwar.github.io/london-weather-prediction/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-results-dark.svg"><img src="assets/button-results-light.svg" height="40" alt="View results"></picture></a> <a href="https://github.com/sagarkatakwar/london-weather-prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-code-dark.svg"><img src="assets/button-code-light.svg" height="40" alt="View code"></picture></a>

</details>

<details>
<summary><b>Lab temperature monitor</b>: alerts when a lab gets too hot</summary>
<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/steps-lab-dark.svg"><img src="assets/steps-lab-light.svg" width="640" alt="Three steps: measure the lab temperature, check it against a limit, and send app and SMS alerts and sound a buzzer if it is too hot."></picture>

The demo alerts once when the lab passes the limit, and not again until it has cooled down. That way a noisy reading near the limit can't send the same SMS over and over.

**Built with:** ESP32 and a DHT temperature sensor. The demo is JavaScript.

The original code isn't on GitHub. The demo is a new simulation of the node, and you can overheat the lab yourself.

<a href="https://sagarkatakwar.github.io/lab-temperature-monitor/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-demo-dark.svg"><img src="assets/button-demo-light.svg" height="40" alt="Open live demo"></picture></a> <a href="https://github.com/sagarkatakwar/lab-temperature-monitor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-code-dark.svg"><img src="assets/button-code-light.svg" height="40" alt="View code"></picture></a>

</details>

<details>
<summary><b>Soil and light dashboard</b>: a plant sensor that warns about too much water or light</summary>
<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/steps-soil-dark.svg"><img src="assets/steps-soil-light.svg" width="640" alt="Four steps: sensors read soil moisture and light, an ESP32 checks if either is too high, ThingSpeak stores the readings, and the dashboard shows charts and warnings."></picture>

**Built with:** ESP32, FC-28 soil sensor, LDR, ThingSpeak, JavaScript

A team hackathon project from April 2025. The hardware is no longer connected, so the demo uses simulated data.

<a href="https://sagarkatakwar.github.io/soil-light-monitor/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-live-dark.svg"><img src="assets/button-live-light.svg" height="40" alt="Open live dashboard"></picture></a> <a href="https://github.com/sagarkatakwar/soil-light-monitor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-code-dark.svg"><img src="assets/button-code-light.svg" height="40" alt="View code"></picture></a>

</details>

## Tools I use, from sensor to screen

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tools-dark.svg"><img src="assets/tools-light.svg" width="640" alt="Build: ESP32, Arduino, Raspberry Pi, C, PCBs in EasyEDA. Sense: GPS, soil, light and temperature sensors. Send: GSM, Supabase, ThingSpeak. Learn: Python, pandas, scikit-learn, Kalman filters. Show: Flutter, JavaScript, Power BI, Grafana."></picture>
