BINARY := main

.PHONY: build run-ax run-phoenix clean

build:
	go build -o $(BINARY) .

run-ax: build
	ARIZE_SPACE_ID=$(ARIZE_SPACE_ID) \
	ARIZE_API_KEY=$(ARIZE_API_KEY) \
	ANTHROPIC_API_KEY=$(ANTHROPIC_API_KEY) \
	./$(BINARY) -backend=ax

run-phoenix: build
	ANTHROPIC_API_KEY=$(ANTHROPIC_API_KEY) \
	PHOENIX_ENDPOINT=$(or $(PHOENIX_ENDPOINT),localhost:6006) \
	./$(BINARY) -backend=phoenix

clean:
	rm -f $(BINARY)
