# B3B33KUI – Cybernetics and Artificial Intelligence

This repository contains source code and solutions to practical programming assignments from the course **B3B33KUI – Cybernetics and Artificial Intelligence** at the Faculty of Electrical Engineering, Czech Technical University in Prague.

The assignments are implemented primarily in **Python** and focus on fundamental algorithms in artificial intelligence, decision-making, state-space search, and machine learning.

## Repository Contents

### N-Puzzle Solvability

Implementation of an algorithm that determines whether a given N-puzzle configuration is solvable. The solution works with 3 × 3 and 4 × 4 boards and evaluates the arrangement of individual tiles.

### State-Space Search

An agent that searches for the least-cost path between an initial and a goal state in a maze environment. The solution considers different transition costs, uses suitable data structures for managing open states, and reconstructs the resulting path.

The assignment demonstrates:

* graph search,
* algorithm completeness and optimality,
* heuristic search,
* priority queues,
* path cost evaluation.

### Reversi

Implementation of an automated player for the board game Reversi. The agent evaluates possible moves, simulates the future development of the game, and selects a move based on a game strategy and heuristic board evaluation.

The solution practices:

* adversarial search,
* the minimax algorithm,
* game-tree pruning,
* heuristic state evaluation,
* decision-making under time constraints.

### Markov Decision Processes

Solution of sequential decision-making under uncertainty using a Markov decision process. The program creates an optimal policy for individual environment states.

The implemented methods include:

* **Value Iteration**,
* **Policy Iteration**,
* state-value calculation,
* optimal action selection,
* rewards and discount factors.

### Reinforcement Learning

An agent learns a suitable strategy by exploring an unknown environment and gradually builds a policy based on the rewards it receives.

The code focuses on:

* interaction between the agent and the environment,
* exploration and exploitation,
* state-value and action-value updates,
* Q-value tables,
* maximization of expected cumulative reward.

### Handwritten Character Classification

Implementation of classifiers for recognizing letters and digits from small grayscale images.

The solution includes:

* loading image data in PNG format,
* loading ground-truth labels from DSV files,
* converting images into numerical vectors,
* calculating distances between images,
* a **k-nearest neighbors classifier**,
* a **naive Bayes classifier**,
* exporting classification results,
* evaluating error rates and confusion matrices.

The program can be controlled using command-line arguments and allows the user to select the classification algorithm and its parameters.

### Selecting the Optimal Classifier

Analysis of the results of several binary classifiers and selection of the most suitable classifier and decision threshold.

The solution uses metrics and tools such as:

* sensitivity and specificity,
* false-positive and false-negative results,
* confusion matrices,
* ROC curves,
* decision-threshold selection,
* classifier comparison based on application requirements.

## Technologies Used

* Python 3
* NumPy
* Pillow
* Gym
* Matplotlib
* Kuimaze environment

## Note

This repository contains student solutions created as part of the course. The code is intended primarily for educational, demonstration, and archival purposes.
