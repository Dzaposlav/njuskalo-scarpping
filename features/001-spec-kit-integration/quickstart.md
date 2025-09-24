# Quickstart: Using Spec-Kit with Njuskalo Scraper

## Overview
This guide shows how to use Spec-Kit commands to plan and manage scraping features for the Njuskalo scraper.

## Prerequisites
- Python 3.12+ and Poetry installed
- Njuskalo scraper project set up
- Spec-Kit installed (`.specify` and `.roo` directories in project root)

## Basic Workflow

### 1. Create a New Feature
```bash
./.specify/scripts/bash/create-new-feature.sh "Your feature description"
```
Example: `./.specify/scripts/bash/create-new-feature.sh "Add price trend analysis"`

### 2. Plan the Feature
```bash
./.specify/scripts/bash/setup-plan.sh
```
This generates `plan.md` in the feature directory.

### 3. Generate Tasks
```bash
./.specify/scripts/bash/check-prerequisites.sh --require-tasks
```
Then use `/tasks` command to generate `tasks.md`.

### 4. Execute Tasks
Work through the tasks in `tasks.md` to implement the feature.

## Example: Adding a New Scraping Target

1. **Create feature**: `./.specify/scripts/bash/create-new-feature.sh "Scrape new district listings"`
2. **Plan**: The plan will include:
   - Research on the new district's website structure
   - Data model for additional fields
   - Tasks for implementing the new scraper module
3. **Implement**: Follow the generated tasks to add the new functionality.

## Integration Points
- Spec-Kit features are stored in `features/` directory
- Existing scraper code remains in `src/`
- Use Spec-Kit for planning, keep implementation in existing codebase

## Tips
- Always check `research.md` for technical decisions
- Use `data-model.md` to understand data structures
- Follow tasks in order for smooth implementation

## Support
- Refer to Spec-Kit documentation for command details
- Check existing examples in `features/001-spec-kit-integration/`