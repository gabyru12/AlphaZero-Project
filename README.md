# AlphaZero Project

An implementation of the AlphaZero algorithm for mastering board games like Gomoku and Pente. This project combines Monte Carlo Tree Search (MCTS), deep neural networks, and reinforcement learning to create a self-learning game AI that can achieve superhuman performance.

## Overview

AlphaZero is a groundbreaking reinforcement learning algorithm developed by DeepMind that mastered games like Go, Chess, and Shogi through self-play and neural network training. This implementation extends AlphaZero to play Gomoku and Pente, demonstrating the algorithm's versatility across different board game domains.

## Key Features

### Games Supported
- **Gomoku**: Five-in-a-row on a 15x15 board
- **Pente**: Five-in-a-row with capture mechanics

### Algorithm Components
- **Monte Carlo Tree Search (MCTS)**: Tree search with neural network guidance
- **Deep Neural Network**: Convolutional residual network for move evaluation
- **Self-Play Training**: AI improves by playing against itself
- **Experience Replay**: Efficient learning from past games

### Training Features
- **Parallel Self-Play**: Multiple games played simultaneously
- **Dynamic Evaluation**: Neural network updated with latest training data
- **Temperature-Scheduled Exploration**: Balances exploration vs. exploitation
- **Comprehensive Metrics**: Detailed tracking of training progress

### Player Types
- **AlphaZero Player**: Full AlphaZero implementation
- **MCTS Player**: Traditional Monte Carlo Tree Search
- **Human Player**: Interactive human gameplay
- **Random Player**: Baseline for comparison

## Project Structure

```
11.AlphaZeroProject/
└── Project/                          # Main implementation
    ├── Core Components/
    │   ├── network.py                # PyTorch neural network architecture
    │   ├── train.py                  # Self-play training loop
    │   └── play.py                   # Game interface and player management
    │
    ├── Games/
    │   ├── games/
    │   │   ├── gomoku.py             # Gomoku game rules and logic
    │   │   ├── pente.py              # Pente game rules and logic
    │   │   └── __init__.py
    │   └── players/
    │       ├── player_alpha.py       # AlphaZero player implementation
    │       ├── player_alpha2.py      # Alternative AlphaZero variant
    │       ├── player_mcts.py        # MCTS player implementation
    │       ├── player_human.py       # Human player interface
    │       └── __init__.py
    │
    ├── MCTS Implementation/
    │   └── mcts/
    │       ├── new_mcts_alpha.py     # Main MCTS algorithm
    │       └── (other MCTS variants)
    │
    ├── Training Data/
    │   ├── models/                   # Saved neural network checkpoints
    │   └── metrics/                  # Training progress metrics
    │
    ├── Analysis/
    │   ├── metrics_analysis.ipynb    # Training metrics visualization
    │   └── interface_menus/          # UI components
    │
    ├── Utilities/
    │   ├── interface_pygame.py       # Pygame-based game interface
    │   ├── play_before.py            # Pre-training game testing
    │   ├── play_loop.py              # Continuous evaluation
    │   └── mirror_log.txt            # Training log
    │
    └── __pycache__/                  # Python cache files
```

## Technical Architecture

### Neural Network
- **Architecture**: Convolutional residual network
- **Input**: Board state representation
- **Outputs**: 
  - Policy head: Move probability distribution
  - Value head: Position evaluation (-1 to 1)
- **Training**: Supervised learning on self-play data

### MCTS Algorithm
- **Selection**: UCB1 formula with neural network priors
- **Expansion**: New nodes added to search tree
- **Simulation**: Neural network evaluation (no rollout)
- **Backpropagation**: Update tree with results

### Training Pipeline
1. **Self-Play**: Generate training data through AI vs AI games
2. **Data Storage**: Save (state, policy, value) tuples
3. **Network Training**: Update neural network parameters
4. **Evaluation**: Test new network against previous version
5. **Iteration**: Repeat with improved network

## Installation and Setup

### Prerequisites
- Python 3.8+
- PyTorch 1.9+
- CUDA (optional, for GPU acceleration)

### Dependencies
```bash
pip install torch torchvision torchaudio
pip install numpy matplotlib pygame
```

### Running the System

#### Training AlphaZero
```bash
python train.py
```
- Starts the self-play training loop
- Saves models and metrics to respective directories
- Monitor progress through generated metrics files

#### Playing Games
```bash
python play.py
```
- Interactive game selection and player configuration
- Choose between Gomoku and Pente
- Select player types (AlphaZero, MCTS, Human)

#### Analyzing Training Progress
```bash
jupyter notebook metrics_analysis.ipynb
```
- Visualize training curves and performance metrics
- Compare different training runs
- Analyze game statistics and learning progress

## Usage Examples

### Basic Game Setup
```python
from games.gomoku import Gomoku
from players.player_alpha import Player as AlphaPlayer

# Initialize game
game = Gomoku(board_size=15)

# Create AlphaZero player
player = AlphaPlayer(game.get_rules(), game.get_board_size())

# Make a move
move = player.get_move(game.get_board(), game.get_current_player())
```

### Training Configuration
```python
# Training parameters in train.py
NUM_ITERATIONS = 100          # Training iterations
NUM_GAMES_PER_ITER = 100      # Self-play games per iteration
NUM_MCTS_SIMS = 800          # MCTS simulations per move
BATCH_SIZE = 2048            # Training batch size
LEARNING_RATE = 0.001        # Neural network learning rate
```

### Model Evaluation
```python
# Load trained model
model = PyTorchModel(board_size=15, action_size=225)
model.load_checkpoint('models/checkpoint_50.pth')

# Evaluate position
board_state = game.get_board()
policy, value = model.predict(board_state)
```

## Key Algorithms

### Monte Carlo Tree Search
```python
def search(self, state):
    # Selection: traverse tree using UCB
    leaf = self.select_leaf(state)
    
    # Expansion: add new nodes
    self.expand_node(leaf)
    
    # Evaluation: neural network prediction
    policy, value = self.neural_net.predict(leaf.state)
    
    # Backpropagation: update tree
    self.backpropagate(leaf, value)
```

### Neural Network Training
- **Loss Function**: Combined policy and value loss
- **Optimization**: Adam optimizer with learning rate scheduling
- **Regularization**: Weight decay and dropout

### Self-Play Data Generation
- **Temperature Scheduling**: High temperature for exploration, low for exploitation
- **Data Augmentation**: Board symmetries and rotations
- **Experience Replay**: Balanced sampling from recent games

## Performance Metrics

### Training Metrics
- **Policy Loss**: Cross-entropy between predicted and played moves
- **Value Loss**: Mean squared error for position evaluation
- **Total Loss**: Weighted combination of policy and value losses
- **Elo Rating**: Relative strength compared to baseline players

### Game Statistics
- **Win Rate**: Percentage of games won
- **Average Game Length**: Number of moves per game
- **Move Time**: Average time per move decision
- **Exploration Rate**: Diversity of moves played

## Analysis and Visualization

### Metrics Analysis Notebook
The `metrics_analysis.ipynb` provides:
- **Performance Comparison**: Different model versions
- **Game Length Analysis**: Learning efficiency metrics
- **Move Quality Assessment**: Policy network evaluation

### Key Insights
- **Learning Progress**: How quickly the AI improves
- **Overfitting Detection**: Validation performance monitoring
- **Hyperparameter Impact**: Sensitivity analysis
- **Computational Efficiency**: Training time and resource usage

## Games Implemented

### Gomoku
- **Board Size**: 15x15
- **Objective**: Connect 5 stones in a row
- **Rules**: Free placement, no restrictions
- **Complexity**: High branching factor

### Pente
- **Board Size**: 19x19 (configurable)
- **Objective**: Connect 5 stones or capture 5 pairs
- **Special Rules**: 
  - Opening restrictions
  - Capture mechanics (remove opponent pairs)
- **Strategy**: Balance between attack and defense

## Research Context

This implementation demonstrates:
- **Reinforcement Learning**: Self-play and neural network training
- **Game Theory**: Optimal play in perfect information games
- **Deep Learning**: Convolutional networks for board evaluation
- **Search Algorithms**: MCTS with neural network guidance

### AlphaZero Innovations
- **No Domain Knowledge**: Learns from scratch through self-play
- **General Algorithm**: Applicable to any perfect information game
- **Sample Efficiency**: Learns from generated experience
- **Superhuman Performance**: Exceeds human champions

## Future Enhancements

### Algorithm Improvements
- **Parallel MCTS**: Asynchronous search workers
- **Network Architecture**: Transformer-based models
- **Advanced Training**: Population-based training

### New Games
- **Chess**: Classical board game implementation
- **Shogi**: Japanese chess variant
- **Hex**: Connection game on hexagonal board

### Features
- **Human-AI Training**: Learn from human games
- **Multi-Game Training**: Transfer learning across games
- **Real-time Analysis**: Live training visualization

## References

### Original AlphaZero Paper
- Silver, D., et al. "Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm." arXiv (2017)

### Key Research
- **MCTS**: Monte Carlo Tree Search foundations
- **Neural Networks**: Deep learning for game playing
- **Self-Play**: Learning through self-generated data

### Related Implementations
- **Leela Chess Zero**: Open-source Chess engine
- **ELF OpenGo**: Go playing AI
- **KataGo**: Advanced Go engine

## Contributing

This is a research project. Contributions welcome for:
- Algorithm optimizations
- New game implementations
- Performance improvements
- Documentation enhancements
- Bug fixes and testing

## License

Academic/research use. Please cite the AlphaZero paper and this implementation if used in research.

## Acknowledgments

- DeepMind for the AlphaZero algorithm
- Open-source community for PyTorch and related tools
- Research community for game-playing AI advancements