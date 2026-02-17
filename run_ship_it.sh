#!/bin/bash
# Ship-It Launcher Script
# Single-command bootstrap and execution for the Ship-It Landing Page Generator
# Usage: ./run_ship_it.sh

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m' # No Color

# Project directory
PROJECT_DIR="/root/GLM5demo"
VENV_DIR="$PROJECT_DIR/venv"
PYTHON_EXEC="/usr/bin/python3"

echo -e "${CYAN}${BOLD}"
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                    Ship-It Launcher                        ║"
echo "║              Autonomous Landing Page Generator             ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# Step 1: Check Python availability
echo -e "${BLUE}[1/5]${NC} Checking Python availability..."
if [ ! -f "$PYTHON_EXEC" ]; then
    echo -e "${RED}✗ Python 3 not found at $PYTHON_EXEC${NC}"
    exit 1
fi
PYTHON_VERSION=$($PYTHON_EXEC --version 2>&1)
echo -e "${GREEN}✓${NC} Found $PYTHON_VERSION"

# Step 2: Check/Create Virtual Environment
echo -e "${BLUE}[2/5]${NC} Setting up virtual environment..."
if [ ! -d "$VENV_DIR" ]; then
    echo -e "${YELLOW}  Creating new virtual environment...${NC}"
    $PYTHON_EXEC -m venv "$VENV_DIR"
    echo -e "${GREEN}✓${NC} Virtual environment created"
else
    echo -e "${GREEN}✓${NC} Virtual environment exists"
fi

# Step 3: Activate virtual environment
echo -e "${BLUE}[3/5]${NC} Activating virtual environment..."
source "$VENV_DIR/bin/activate"
echo -e "${GREEN}✓${NC} Virtual environment activated"

# Step 4: Install/Verify Dependencies
echo -e "${BLUE}[4/5]${NC} Checking dependencies..."

# Check if torch is installed
if ! python -c "import torch" 2>/dev/null; then
    echo -e "${YELLOW}  Installing PyTorch (this may take a few minutes)...${NC}"
    pip install torch --index-url https://download.pytorch.org/whl/cu121 --quiet
    echo -e "${GREEN}✓${NC} PyTorch installed"
else
    echo -e "${GREEN}✓${NC} PyTorch already installed"
fi

# Verify GPU availability
echo -e "${BLUE}[5/5]${NC} Verifying GPU availability..."
GPU_CHECK=$(python -c "import torch; print('CUDA' if torch.cuda.is_available() else 'CPU')" 2>/dev/null || echo "CPU")

if [ "$GPU_CHECK" = "CUDA" ]; then
    GPU_NAME=$(python -c "import torch; print(torch.cuda.get_device_name(0))" 2>/dev/null || echo "Unknown GPU")
    GPU_MEMORY=$(python -c "import torch; print(f'{torch.cuda.get_device_properties(0).total_memory / 1e9:.1f}GB')" 2>/dev/null || echo "Unknown")
    echo -e "${GREEN}✓${NC} GPU detected: ${BOLD}$GPU_NAME${NC} ($GPU_MEMORY)"
else
    echo -e "${YELLOW}⚠${NC}  No GPU detected - running in CPU mode"
fi

echo ""
echo -e "${GREEN}${BOLD}All systems ready!${NC}"
echo -e "${CYAN}Launching Ship-It CLI...${NC}"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Launch the Python CLI
cd "$PROJECT_DIR"
python ship_it.py "$@"

# Deactivate venv on exit
deactivate 2>/dev/null || true
