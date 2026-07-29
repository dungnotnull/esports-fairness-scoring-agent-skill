#!/usr/bin/env bash

###############################################################################
# Project Setup Script for esports-fairness-scoring
# Creates necessary directories, installs dependencies, and initializes config
###############################################################################

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Project root
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

echo -e "${GREEN}=== esports-fairness-scoring Setup ===${NC}\n"

# Create necessary directories
echo -e "${YELLOW}Creating directory structure...${NC}"
mkdir -p logs
mkdir -p scripts/hooks
mkdir -p data/cache
mkdir -p data/crawl-output

# Check Python version
echo -e "${YELLOW}Checking Python version...${NC}"
PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
echo "Found Python $PYTHON_VERSION"

# Install dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
else
    echo -e "${RED}requirements.txt not found!${NC}"
    exit 1
fi

# Validate configuration
echo -e "${YELLOW}Validating configuration...${NC}"
if [ -f "config/settings.py" ]; then
    python -c "from config.settings import get_config; get_config().validate()"
    echo -e "${GREEN}Configuration valid${NC}"
else
    echo -e "${RED}config/settings.py not found!${NC}"
    exit 1
fi

# Validate skill registry
echo -e "${YELLOW}Validating skill registry...${NC}"
if [ -f "SKILL.md" ]; then
    python scripts/validate_skill_registry.py
else
    echo -e "${YELLOW}SKILL.md not found (skipping validation)${NC}"
fi

# Check knowledge base
echo -e "${YELLOW}Checking knowledge base...${NC}"
if [ -f "SECOND-KNOWLEDGE-BRAIN.md" ]; then
    ENTRIES=$(grep -c "^## " SECOND-KNOWLEDGE-BRAIN.md || echo "0")
    echo "Knowledge base has $ENTRIES sections"
else
    echo -e "${YELLOW}SECOND-KNOWLEDGE-BRAIN.md not found yet${NC}"
fi

# Make scripts executable
echo -e "${YELLOW}Making scripts executable...${NC}"
chmod +x scripts/*.sh 2>/dev/null || true

echo -e "\n${GREEN}=== Setup Complete ===${NC}"
echo -e "\nNext steps:"
echo -e "  1. Run tests: ${YELLOW}make test${NC}"
echo -e "  2. Run validation: ${YELLOW}make validate${NC}"
echo -e "  3. Initialize knowledge base: ${YELLOW}python tools/knowledge_updater.py --dry-run${NC}"
