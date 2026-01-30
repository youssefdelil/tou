# Makefile for Chaotic Physical System
# نظام فيزيائي فوضوي - Makefile

# Compiler settings
CXX = g++
CXXFLAGS = -std=c++17 -O3 -Wall -Wextra -Wpedantic
LDFLAGS = 
TARGET = chaotic_system
SOURCE = chaotic_system.cpp

# Platform detection
ifeq ($(OS),Windows_NT)
    TARGET_EXT = .exe
    RM = del /Q
    PYTHON = python
else
    TARGET_EXT = 
    RM = rm -f
    PYTHON = python3
endif

# Full target name
EXECUTABLE = $(TARGET)$(TARGET_EXT)

# Default target
all: $(EXECUTABLE)

# Compile the program
$(EXECUTABLE): $(SOURCE)
	@echo "================================================"
	@echo "Compiling Chaotic Physical System..."
	@echo "================================================"
	$(CXX) $(CXXFLAGS) $(SOURCE) -o $(EXECUTABLE) $(LDFLAGS)
	@echo ""
	@echo "✅ Compilation successful!"
	@echo "   Executable: $(EXECUTABLE)"
	@echo ""

# Run the simulation
run: $(EXECUTABLE)
	@echo "================================================"
	@echo "Running Chaotic System Simulation..."
	@echo "================================================"
	@echo ""
	./$(EXECUTABLE)
	@echo ""
	@echo "✅ Simulation completed!"
	@echo ""

# Visualize results (requires Python + matplotlib)
visualize: chaotic_system_output.csv
	@echo "================================================"
	@echo "Visualizing Results..."
	@echo "================================================"
	@echo ""
	$(PYTHON) visualize_chaos.py
	@echo ""
	@echo "✅ Visualization completed!"
	@echo ""

# Full workflow: compile, run, and visualize
complete: all run visualize
	@echo "================================================"
	@echo "Complete workflow finished!"
	@echo "================================================"

# Clean build artifacts
clean:
	@echo "Cleaning build artifacts..."
	$(RM) $(EXECUTABLE)
	@echo "✅ Clean completed!"

# Clean all generated files
cleanall: clean
	@echo "Cleaning all generated files..."
	$(RM) chaotic_system_output.csv
	$(RM) *.png
	@echo "✅ All files cleaned!"

# Debug build (with debug symbols)
debug: CXXFLAGS += -g -DDEBUG
debug: $(EXECUTABLE)
	@echo "✅ Debug build completed!"

# Optimized build (maximum optimization)
optimize: CXXFLAGS = -std=c++17 -O3 -march=native -flto -DNDEBUG
optimize: $(EXECUTABLE)
	@echo "✅ Optimized build completed!"

# Help target
help:
	@echo "================================================"
	@echo "Chaotic Physical System - Makefile Help"
	@echo "================================================"
	@echo ""
	@echo "Available targets:"
	@echo "  make              - Compile the program (default)"
	@echo "  make all          - Same as 'make'"
	@echo "  make run          - Compile and run simulation"
	@echo "  make visualize    - Visualize results with Python"
	@echo "  make complete     - Compile, run, and visualize"
	@echo "  make clean        - Remove executable"
	@echo "  make cleanall     - Remove all generated files"
	@echo "  make debug        - Build with debug symbols"
	@echo "  make optimize     - Build with maximum optimization"
	@echo "  make help         - Show this help message"
	@echo ""
	@echo "Examples:"
	@echo "  make run          - Quick compile and run"
	@echo "  make complete     - Full workflow"
	@echo ""

# Lyapunov analysis
LYAPUNOV_TARGET = lyapunov_analysis
LYAPUNOV_SOURCE = lyapunov_analysis.cpp
LYAPUNOV_EXECUTABLE = $(LYAPUNOV_TARGET)$(TARGET_EXT)

lyapunov: $(LYAPUNOV_EXECUTABLE)

$(LYAPUNOV_EXECUTABLE): $(LYAPUNOV_SOURCE)
	@echo "================================================"
	@echo "Compiling Lyapunov Analysis..."
	@echo "================================================"
	$(CXX) $(CXXFLAGS) $(LYAPUNOV_SOURCE) -o $(LYAPUNOV_EXECUTABLE) $(LDFLAGS)
	@echo ""
	@echo "✅ Compilation successful!"
	@echo "   Executable: $(LYAPUNOV_EXECUTABLE)"
	@echo ""

run-lyapunov: $(LYAPUNOV_EXECUTABLE)
	@echo "================================================"
	@echo "Running Lyapunov Analysis..."
	@echo "================================================"
	@echo ""
	./$(LYAPUNOV_EXECUTABLE)
	@echo ""
	@echo "✅ Lyapunov analysis completed!"
	@echo ""

visualize-lyapunov: lyapunov_analysis.csv
	@echo "================================================"
	@echo "Visualizing Lyapunov Results..."
	@echo "================================================"
	@echo ""
	$(PYTHON) visualize_lyapunov.py
	@echo ""
	@echo "✅ Visualization completed!"
	@echo ""

lyapunov-complete: lyapunov run-lyapunov visualize-lyapunov
	@echo "================================================"
	@echo "Lyapunov analysis workflow finished!"
	@echo "================================================"

# Comparison example
COMPARISON_TARGET = comparison_example
COMPARISON_SOURCE = comparison_example.cpp
COMPARISON_EXECUTABLE = $(COMPARISON_TARGET)$(TARGET_EXT)

comparison: $(COMPARISON_EXECUTABLE)

$(COMPARISON_EXECUTABLE): $(COMPARISON_SOURCE)
	@echo "================================================"
	@echo "Compiling Comparison Example..."
	@echo "================================================"
	$(CXX) $(CXXFLAGS) $(COMPARISON_SOURCE) -o $(COMPARISON_EXECUTABLE) $(LDFLAGS)
	@echo ""
	@echo "✅ Compilation successful!"
	@echo "   Executable: $(COMPARISON_EXECUTABLE)"
	@echo ""

run-comparison: $(COMPARISON_EXECUTABLE)
	@echo "================================================"
	@echo "Running Comparison Example..."
	@echo "================================================"
	@echo ""
	./$(COMPARISON_EXECUTABLE)
	@echo ""
	@echo "✅ Comparison completed!"
	@echo ""

# Build all programs
all-programs: $(EXECUTABLE) $(LYAPUNOV_EXECUTABLE) $(COMPARISON_EXECUTABLE)
	@echo "✅ All programs compiled successfully!"

# Clean all executables
clean-all-programs:
	@echo "Cleaning all executables..."
	$(RM) $(EXECUTABLE) $(LYAPUNOV_EXECUTABLE) $(COMPARISON_EXECUTABLE)
	@echo "✅ All executables cleaned!"

# Phony targets
.PHONY: all run visualize complete clean cleanall debug optimize help
.PHONY: lyapunov run-lyapunov visualize-lyapunov lyapunov-complete
.PHONY: comparison run-comparison all-programs clean-all-programs
