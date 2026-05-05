# lens-oscillation-model
Damped mass–spring model for crystalline lens oscillations
# Crystalline Lens Oscillation Model

This repository contains a simple numerical implementation of a damped mass–spring model 
used to simulate crystalline lens oscillations following saccadic eye movements.

## Model
The lens is modeled as a forced damped harmonic oscillator:

m x'' + c x' + k x = -m R θ''(t)

where the forcing term is derived from a sigmoid-based saccadic input.

## Description
During a saccade, the eye undergoes rapid angular acceleration. 
Due to inertia, the crystalline lens exhibits a relative motion with respect to the eyeball, 
followed by a damped relaxation. This code simulates that behavior using a simple second-order system.

## Usage
Run the script:

```bash
python main.py
