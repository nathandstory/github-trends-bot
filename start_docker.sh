#!/bin/bash
echo "Building and starting the GitHub Trending Repo Bot container in the background..."
docker-compose up -d --build
echo ""
echo "Container started!"
echo "To view logs, run: docker logs -f github-repo-bot"
echo "To stop the bot, run: ./stop_docker.sh"
