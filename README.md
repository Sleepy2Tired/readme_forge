# Focus Timer CLI  
A distraction-blocking tool for timed focus sprints.

## Features
- Simple command-line interface
- Customizable focus sprint duration
- Automatic distraction blocking
- Progress tracking and reporting
- Lightweight and fast

## Quickstart
To install Focus Timer CLI, use the following command:

```bash
npm install -g focus-timer-cli
```

To run the application, execute:

```bash
focus-timer
```

## Usage Examples
Start a 25-minute focus sprint:

```bash
focus-timer --duration 25
```

View help and available options:

```bash
focus-timer --help
```

## Configuration
You can customize your settings by creating a configuration file named `focus-timer.config.json` in your home directory. Example configuration:

```json
{
  "defaultDuration": 25,
  "distractionBlocker": true
}
```

## Roadmap
- [ ] Add user authentication
- [ ] Integrate with productivity tools (e.g., Trello, Asana)
- [ ] Implement Pomodoro technique support
- [ ] Mobile app version

## FAQ
**Q: Can I change the focus duration?**  
A: Yes, use the `--duration` flag to specify your desired time.

**Q: Does it really block distractions?**  
A: Yes, it temporarily disables notifications during your focus sprint.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.