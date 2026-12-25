# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v1.0.0/).

## [0.1.0] - 2025-02-25

### Added
- Initial release of EnvScout (`envscout`), an MCP server that safely inspects codebase dependencies, configuration files, and active cloud credentials.
- Automated scanning of project files (requirements.txt, pyproject.toml, package.json, Cargo.toml, Dockerfiles, env files, etc.) to identify required environment variables.
- MCP (Model Context Protocol) tool endpoints for discovering, inspecting, and generating environment variable documentation and schemas.
- Comprehensive test suite and CI workflow.
