#!/bin/bash
# deploy-frontend.sh - Deploy the Docusaurus frontend to GitHub Pages

# Exit on any error
set -e

echo "Starting frontend deployment..."

# Navigate to the docusaurus directory
cd my-docusaurus

# Build the site
echo "Building Docusaurus site..."
npm run build

# Deploy to GitHub Pages
echo "Deploying to GitHub Pages..."
npx docusaurus deploy

echo "Frontend deployment completed!"