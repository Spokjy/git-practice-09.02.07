# Changelog

Все заметные изменения проекта фиксируются в этом файле.

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/),
проект придерживается [семантического версионирования](https://semver.org/lang/ru/).

## [Unreleased]

## [1.1.0] - 2026-12-09

### Added
- Функция вычитания `subtract(a, b)` и тест к ней.
- `CHANGELOG.md` в формате Keep a Changelog.
- `CONTRIBUTING.md` с правилами оформления коммитов (Conventional Commits).

### Changed
- Ветка `main` защищена: прямой push запрещён, слияние только через Pull Request с успешным CI.

## [1.0.0] - 2026-12-09

### Added
- Функции `add`, `multiply`, `divide` (с `ZeroDivisionError` при делении на ноль).
- Тесты pytest.
- CI в GitHub Actions (flake8 + pytest) и бейдж статуса в README.
- Автоматическое создание релиза при пуше тега `v*`.

[Unreleased]: https://github.com/Spokjy/git-practice-09.02.07/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/Spokjy/git-practice-09.02.07/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/Spokjy/git-practice-09.02.07/releases/tag/v1.0.0