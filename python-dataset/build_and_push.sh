#!/bin/bash
# Build and push Python dataset Docker image

DOCKER_USERNAME="shrutidss"
DOCKER_REPO="anvil-images"
DATASET_NAME="python-dataset"
TAG="${DOCKER_USERNAME}/${DOCKER_REPO}:${DATASET_NAME}-base"

echo "Building Docker image: $TAG"
echo "=================================="

# Build base image
cd python-dataset
docker build -t "$TAG" .

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build Docker image"
    exit 1
fi

echo "✓ Image built successfully: $TAG"
echo ""
echo "Pushing image to Docker Hub..."
echo "=================================="

# Push to Docker Hub
docker push "$TAG"

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to push Docker image"
    exit 1
fi

echo "✓ Image pushed successfully!"
echo ""
echo "Image details:"
echo "  Repository: $DOCKER_REPO"
echo "  Username: $DOCKER_USERNAME"
echo "  Tag: ${DATASET_NAME}-base"
echo "  Full: $TAG"
