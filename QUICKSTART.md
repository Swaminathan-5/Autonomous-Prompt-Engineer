# 🚀 APE Quick Start Guide

Get APE (Autonomous Prompt Engineer) running in under 5 minutes!

## ⚡ Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
# Copy the environment template
cp env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Test the Installation
```bash
python test_ape.py
```

### 4. Run Your First Project
```bash
python ape.py "Create a simple todo app"
```

## 🔑 Required API Keys

### OpenAI API Key (Required)
- Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
- Add it to your `.env` file: `OPENAI_API_KEY=sk-...`

### Optional API Keys
These are for advanced features like auto-deployment:
- **GitHub**: For repository creation
- **Vercel**: For frontend deployment  
- **Heroku**: For backend deployment
- **Docker**: For containerized deployment

## 📝 Basic Usage Examples

### Create a Web Application
```bash
python ape.py "Build a social media platform for photographers"
```

### Create an API Service
```bash
python ape.py "Create a weather API with caching and rate limiting"
```

### Create a Mobile App
```bash
python ape.py "Develop a fitness tracking app with gamification"
```

### Create a Simple Tool
```bash
python ape.py "Build a password generator with strength checker"
```

## 🎯 What APE Does

1. **Takes your idea** - Just describe what you want in plain English
2. **Expands it** - Creates detailed specifications and architecture
3. **Plans development** - Generates step-by-step development plan
4. **Writes code** - Produces working, production-ready code
5. **Tests & validates** - Ensures everything works correctly
6. **Documents** - Creates comprehensive README and documentation
7. **Deploys** - Optionally deploys to hosting services

## 📁 Project Output

APE generates projects in the `generated_projects/` directory:

```
generated_projects/
├── your_project_name/
│   ├── README.md              # Project documentation
│   ├── PROJECT_PLAN.md        # Detailed development plan
│   ├── APE_SUMMARY.json      # Build metadata
│   ├── step_1/               # Step-by-step outputs
│   ├── step_2/
│   ├── src/                  # Source code
│   ├── docs/                 # Documentation
│   └── ...                   # Other project files
```

## 🛠️ Advanced Features

### View Build Statistics
```bash
python ape.py --stats
```

### Improve Prompts (Learning)
```bash
python ape.py --improve
```

### Custom Project Directory
```bash
python ape.py --project-dir my_projects "Create a blog platform"
```

### Auto-Deploy (Future Feature)
```bash
python ape.py --auto-deploy "Build a portfolio website"
```

## 🔧 Troubleshooting

### Common Issues

**"OpenAI API key not found"**
- Make sure you copied `env.example` to `.env`
- Verify your API key is correct
- Check that the `.env` file is in the same directory as `ape.py`

**"Module not found" errors**
- Run `pip install -r requirements.txt`
- Make sure you're in the correct directory

**"API rate limit exceeded"**
- Check your OpenAI account usage
- Wait a few minutes and try again

**"Permission denied" errors**
- Check file permissions
- Try running as administrator (Windows) or with sudo (Linux/Mac)

### Getting Help

1. **Run the test suite**: `python test_ape.py`
2. **Check the demo**: `python demo.py`
3. **Review the README**: `README.md`
4. **Check project output**: Look in `generated_projects/`

## 🚀 Next Steps

After your first successful project:

1. **Explore the generated code** - Understand what APE created
2. **Customize the project** - Add your own features
3. **Deploy manually** - Put your project online
4. **Try more complex ideas** - Test APE's capabilities
5. **Share feedback** - Help improve APE

## 🎉 Success Indicators

You'll know APE is working when you see:

- ✅ "Idea parsed successfully"
- ✅ "Development plan generated" 
- ✅ "Code generation completed"
- ✅ "Project creation completed"
- 📁 A new project directory with working code

## 🔮 What's Next?

APE is designed to get smarter over time:

- **Learning**: Improves prompts based on successful builds
- **Optimization**: Gets faster and more accurate
- **New Features**: Auto-deployment, testing, and more
- **Integration**: Works with more platforms and services

---

**Ready to build?** Start with a simple idea and watch APE work its magic! 🚀

```bash
python ape.py "Create a simple calculator web app"
```
