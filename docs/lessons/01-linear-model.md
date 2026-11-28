# Lesson 1 — A one-input linear model

Status: in progress, step 1 introduced; learner checkpoint pending.
Date: 2026-11-29. No algorithm implementation or tests have started.

## Step 1: What is a model?

Suppose a sensor outputs voltage and we want to predict temperature. For this
invented calibration example, reference measurements give us these pairs:

| Input voltage x (V) | Measured temperature y (degrees C) |
|---:|---:|
| 0 | 10 |
| 1 | 30 |
| 2 | 50 |

An input is also called a feature; the measured output we want to predict is the target.
Each row is one example. These idealized points lie exactly on a straight line;
real sensor measurements may contain noise, so exact agreement is not generally expected.

Assume each additional volt changes the predicted temperature by a constant amount w.
Multiplying x by w gives the change relative to zero volts. Add the baseline b to
obtain the prediction. This gives equation LM-001:

\[
\hat{y} = wx + b.
\]

- x: the input voltage.
- y: the reference temperature measured for an example.
- y-hat: our predicted temperature; the hat distinguishes prediction from measurement.
- w: the slope or weight, measured in degrees C per volt.
- b: the intercept or bias, measured in degrees C; prediction at zero volts.

This is commonly called a linear model (more precisely, affine when b is nonzero).
The weight and bias are its parameters. Training chooses parameters from examples;
inference evaluates the model using chosen parameters.

## Derive the parameters by inspection

At x = 0, multiplication gives w times 0 = 0, leaving prediction b. The first row
therefore suggests b = 10 degrees C. Each increase of 1 V raises the measured
value by 20 degrees C, giving w = 20 degrees C/V for these idealized examples.

We have inferred these parameters manually. An automated training rule is a later step.

## Worked example: 1.5 V

Using w = 20 and b = 10:

\[
\hat{y} = 20(1.5) + 10 = 30 + 10 = 40\;\text{degrees C}.
\]

Multiplication scales the voltage into a temperature change; addition supplies the
baseline. This is a prediction at a voltage between the supplied examples, not a new
reference measurement or proof that every physical sensor follows this relationship.

## Learner checkpoint

Using the same parameters, what temperature do we predict at x = 0.5 V?
Write out the multiplication and addition. Answer and understanding are not yet recorded.

## Engineering connection and next step

One prediction requires two scalar parameters, one multiplication and one addition:
constant storage and constant operation count. Numerical type, finite-input policy,
overflow behavior, tolerances, ownership and public contracts will be specified before
C++ implementation. No dynamic allocation is needed for this formula.

After the checkpoint, we will quantify prediction error before introducing a training
rule. Later steps will derive a loss, explain parameter updates, work examples, define
contracts, write failing tests, and implement collaboratively. Those steps are pending.
