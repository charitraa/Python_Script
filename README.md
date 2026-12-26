# Python Scripts

A daily-growing collection of Python scripts, generated automatically by the [Gemini API](https://ai.google.dev/) and organized by category.

Every day a GitHub Action picks the next topic from [`topics.txt`](topics.txt), asks Gemini to write a complete, beginner-friendly script for it, saves it under the matching category folder, and updates the list below.

## How it works

1. `.github/workflows/daily.yml` runs on a daily schedule (and can be triggered manually).
2. `generator/generate_script.py` reads the next unused topic from `topics.txt`, builds a prompt from `prompts/python_prompt.txt`, and calls the Gemini API.
3. The generated script is saved as `<Category>/<date>_<topic>.py`.
4. The topic is recorded in `generator/used_topics.txt` so it's never repeated.
5. This README is updated automatically and the change is committed and pushed.

## Categories

Generated scripts land in one of these:

`Automation` `API` `Web` `AI` `CLI` `Utilities` `File` `Image` `Networking` `Database` `Security` `DataScience` `Games` `Projects`

Two folders sit outside that rotation:

- `Learning/` — hand-written practice files and language notes, not generated.
- `assets/` — images, SVGs and JS data files used or produced by the scripts in `Image/`.

## Hand-written scripts

| Script | What it does |
| --- | --- |
| [`Image/ascii_svg.py`](Image/ascii_svg.py) | Converts an image to ASCII art and saves a self-typing animated SVG |
| [`Image/silhouette_js.py`](Image/silhouette_js.py) | Samples an image into a flat JS coordinate array for canvas reveal animations |
| [`Image/ImageCompressor.py`](Image/ImageCompressor.py) | Threaded bulk image compressor |
| [`Image/image_download.py`](Image/image_download.py) | Downloads every image URL in a JSON payload |
| [`Image/decode_sctx.py`](Image/decode_sctx.py) | Decodes Supercell SCTX sprite textures to PNG |
| [`Image/decode_si.py`](Image/decode_si.py) | Decodes Supercell `.si` binary vector files to SVG |
| [`Networking/fileserver.py`](Networking/fileserver.py) | LAN file server for browsing and downloading over the local network |
| [`File/read_file_name.py`](File/read_file_name.py) | Prints the file names inside a folder as asset path entries |
| [`File/remove_webp_image.py`](File/remove_webp_image.py) | Recursively deletes `.webp` files from a folder tree |
| [`Utilities/unicode_to_preeti.py`](Utilities/unicode_to_preeti.py) | Converts DOCX text between Unicode and Preeti encodings |

## Latest Scripts

<!-- LATEST_SCRIPTS_START -->
- 2026-12-26 — **World Sunrise and Sunset Calculator** (Utilities) — [2026-12-26_world_sunrise_and_sunset_calculator.py](Utilities/2026-12-26_world_sunrise_and_sunset_calculator.py)
- 2026-12-25 — **World Timezone Meeting Planner** (Utilities) — [2026-12-25_world_timezone_meeting_planner.py](Utilities/2026-12-25_world_timezone_meeting_planner.py)
- 2026-12-24 — **World Time Zone Meeting Planner** (Utilities) — [2026-12-24_world_time_zone_meeting_planner.py](Utilities/2026-12-24_world_time_zone_meeting_planner.py)
- 2026-12-23 — **World Time Zone Difference Calculator** (Utilities) — [2026-12-23_world_time_zone_difference_calculator.py](Utilities/2026-12-23_world_time_zone_difference_calculator.py)
- 2026-12-22 — **Internet Speed Test Logger** (Utilities) — [2026-12-22_internet_speed_test_logger.py](Utilities/2026-12-22_internet_speed_test_logger.py)
- 2026-12-21 — **Flashcard Creator and Printer** (Projects) — [2026-12-21_flashcard_creator_and_printer.py](Projects/2026-12-21_flashcard_creator_and_printer.py)
- 2026-12-20 — **World Currency Denomination Calculator** (Utilities) — [2026-12-20_world_currency_denomination_calculator.py](Utilities/2026-12-20_world_currency_denomination_calculator.py)
- 2026-12-19 — **World Time Zone Meeting Planner** (Utilities) — [2026-12-19_world_time_zone_meeting_planner.py](Utilities/2026-12-19_world_time_zone_meeting_planner.py)
- 2026-12-17 — **World Timezone Converter** (Utilities) — [2026-12-17_world_timezone_converter.py](Utilities/2026-12-17_world_timezone_converter.py)
- 2026-12-16 — **Robots.txt Parser and Validator** (Web) — [2026-12-16_robots_txt_parser_and_validator.py](Web/2026-12-16_robots_txt_parser_and_validator.py)
- 2026-12-15 — **Favicon Downloader** (Web) — [2026-12-15_favicon_downloader.py](Web/2026-12-15_favicon_downloader.py)
- 2026-12-14 — **Flashlight App Control Simulator** (Projects) — [2026-12-14_flashlight_app_control_simulator.py](Projects/2026-12-14_flashlight_app_control_simulator.py)
- 2026-12-13 — **UUID Generator** (Utilities) — [2026-12-13_uuid_generator.py](Utilities/2026-12-13_uuid_generator.py)
- 2026-12-12 — **World Time Zone Meeting Planner** (Utilities) — [2026-12-12_world_time_zone_meeting_planner.py](Utilities/2026-12-12_world_time_zone_meeting_planner.py)
- 2026-12-11 — **Random Quote Generator** (Utilities) — [2026-12-11_random_quote_generator.py](Utilities/2026-12-11_random_quote_generator.py)
- 2026-12-10 — **Tip Calculator** (Utilities) — [2026-12-10_tip_calculator.py](Utilities/2026-12-10_tip_calculator.py)
- 2026-12-09 — **SSL Certificate Expiry Checker** (Security) — [2026-12-09_ssl_certificate_expiry_checker.py](Security/2026-12-09_ssl_certificate_expiry_checker.py)
- 2026-12-08 — **Countdown Timer with Sound Alert** (Utilities) — [2026-12-08_countdown_timer_with_sound_alert.py](Utilities/2026-12-08_countdown_timer_with_sound_alert.py)
- 2026-12-06 — **Stopwatch and Lap Timer** (Utilities) — [2026-12-06_stopwatch_and_lap_timer.py](Utilities/2026-12-06_stopwatch_and_lap_timer.py)
- 2026-12-05 — **Flashcard Quiz App** (Projects) — [2026-12-05_flashcard_quiz_app.py](Projects/2026-12-05_flashcard_quiz_app.py)
- 2026-12-04 — **ASCII Art Generator** (Utilities) — [2026-12-04_ascii_art_generator.py](Utilities/2026-12-04_ascii_art_generator.py)
- 2026-12-03 — **World Clock Tool** (Utilities) — [2026-12-03_world_clock_tool.py](Utilities/2026-12-03_world_clock_tool.py)
- 2026-12-02 — **Markdown Table Generator** (Utilities) — [2026-12-02_markdown_table_generator.py](Utilities/2026-12-02_markdown_table_generator.py)
- 2026-12-01 — **Duplicate Line Remover** (Utilities) — [2026-12-01_duplicate_line_remover.py](Utilities/2026-12-01_duplicate_line_remover.py)
- 2026-11-29 — **YAML to JSON Converter** (Utilities) — [2026-11-29_yaml_to_json_converter.py](Utilities/2026-11-29_yaml_to_json_converter.py)
- 2026-11-28 — **Simple Task Scheduler** (Automation) — [2026-11-28_simple_task_scheduler.py](Automation/2026-11-28_simple_task_scheduler.py)
- 2026-11-26 — **Web Form Filler** (Automation) — [2026-11-26_web_form_filler.py](Automation/2026-11-26_web_form_filler.py)
- 2026-11-25 — **Folder Size Reporter** (File) — [2026-11-25_folder_size_reporter.py](File/2026-11-25_folder_size_reporter.py)
- 2026-11-24 — **Basic HTML Table to CSV Converter** (Web) — [2026-11-24_basic_html_table_to_csv_converter.py](Web/2026-11-24_basic_html_table_to_csv_converter.py)
- 2026-11-24 — **Simple Note-Taking App** (Projects) — [2026-11-24_simple_note_taking_app.py](Projects/2026-11-24_simple_note_taking_app.py)
- 2026-11-22 — **System Process Monitor** (Utilities) — [2026-11-22_system_process_monitor.py](Utilities/2026-11-22_system_process_monitor.py)
- 2026-11-21 — **Daily Journal App** (Projects) — [2026-11-21_daily_journal_app.py](Projects/2026-11-21_daily_journal_app.py)
- 2026-11-20 — **EXIF Metadata Reader** (File) — [2026-11-20_exif_metadata_reader.py](File/2026-11-20_exif_metadata_reader.py)
- 2026-11-19 — **File Integrity Monitor** (Security) — [2026-11-19_file_integrity_monitor.py](Security/2026-11-19_file_integrity_monitor.py)
- 2026-11-18 — **Image Cropper** (Image) — [2026-11-18_image_cropper.py](Image/2026-11-18_image_cropper.py)
- 2026-11-16 — **Markdown Link Extractor** (File) — [2026-11-16_markdown_link_extractor.py](File/2026-11-16_markdown_link_extractor.py)
- 2026-11-15 — **Movie Info Fetcher** (API) — [2026-11-15_movie_info_fetcher.py](API/2026-11-15_movie_info_fetcher.py)
- 2026-11-14 — **Large File Splitter** (File) — [2026-11-14_large_file_splitter.py](File/2026-11-14_large_file_splitter.py)
- 2026-11-13 — **Color Code Converter** (Utilities) — [2026-11-13_color_code_converter.py](Utilities/2026-11-13_color_code_converter.py)
- 2026-11-11 — **PDF Page Extractor** (File) — [2026-11-11_pdf_page_extractor.py](File/2026-11-11_pdf_page_extractor.py)
- 2026-11-10 — **Timestamp Converter** (Utilities) — [2026-11-10_timestamp_converter.py](Utilities/2026-11-10_timestamp_converter.py)
- 2026-11-08 — **E-commerce Price Tracker** (Web) — [2026-11-08_e_commerce_price_tracker.py](Web/2026-11-08_e_commerce_price_tracker.py)
- 2026-11-07 — **Workout Tracker (CLI)** (Projects) — [2026-11-07_workout_tracker_cli.py](Projects/2026-11-07_workout_tracker_cli.py)
- 2026-11-06 — **Desktop Cleaner** (Automation) — [2026-11-06_desktop_cleaner.py](Automation/2026-11-06_desktop_cleaner.py)
- 2026-11-05 — **Batch Text Replacer** (File) — [2026-11-05_batch_text_replacer.py](File/2026-11-05_batch_text_replacer.py)
- 2026-11-04 — **Website Change Detector** (Web) — [2026-11-04_website_change_detector.py](Web/2026-11-04_website_change_detector.py)
- 2026-11-03 — **Text File Differ** (Utilities) — [2026-11-03_text_file_differ.py](Utilities/2026-11-03_text_file_differ.py)
- 2026-11-02 — **Dictionary Lookup Tool** (API) — [2026-11-02_dictionary_lookup_tool.py](API/2026-11-02_dictionary_lookup_tool.py)
- 2026-11-01 — **Stock Price Tracker** (API) — [2026-11-01_stock_price_tracker.py](API/2026-11-01_stock_price_tracker.py)
- 2026-10-31 — **Number Base Converter** (CLI) — [2026-10-31_number_base_converter.py](CLI/2026-10-31_number_base_converter.py)
- 2026-10-30 — **Image Downloader** (Web) — [2026-10-30_image_downloader.py](Web/2026-10-30_image_downloader.py)
- 2026-10-29 — **Empty Folder Cleaner** (File) — [2026-10-29_empty_folder_cleaner.py](File/2026-10-29_empty_folder_cleaner.py)
- 2026-10-28 — **CSV to SQLite Importer** (Database) — [2026-10-28_csv_to_sqlite_importer.py](Database/2026-10-28_csv_to_sqlite_importer.py)
- 2026-10-27 — **Two Factor Code Generator** (Security) — [2026-10-27_two_factor_code_generator.py](Security/2026-10-27_two_factor_code_generator.py)
- 2026-10-26 — **Timezone Converter** (Utilities) — [2026-10-26_timezone_converter.py](Utilities/2026-10-26_timezone_converter.py)
- 2026-10-25 — **URL Shortener** (Utilities) — [2026-10-25_url_shortener.py](Utilities/2026-10-25_url_shortener.py)
- 2026-10-24 — **Simple Recommendation Engine** (AI) — [2026-10-24_simple_recommendation_engine.py](AI/2026-10-24_simple_recommendation_engine.py)
- 2026-10-23 — **Keyword Extractor** (AI) — [2026-10-23_keyword_extractor.py](AI/2026-10-23_keyword_extractor.py)
- 2026-10-21 — **Snake Game (Console)** (Games) — [2026-10-21_snake_game_console.py](Games/2026-10-21_snake_game_console.py)
- 2026-10-20 — **Memory Card Game** (Games) — [2026-10-20_memory_card_game.py](Games/2026-10-20_memory_card_game.py)
- 2026-10-19 — **CSV Data Merger** (DataScience) — [2026-10-19_csv_data_merger.py](DataScience/2026-10-19_csv_data_merger.py)
- 2026-10-18 — **Word Frequency Counter** (DataScience) — [2026-10-18_word_frequency_counter.py](DataScience/2026-10-18_word_frequency_counter.py)
- 2026-10-17 — **Contact Book Manager** (Projects) — [2026-10-17_contact_book_manager.py](Projects/2026-10-17_contact_book_manager.py)
- 2026-10-16 — **Library Management System** (Projects) — [2026-10-16_library_management_system.py](Projects/2026-10-16_library_management_system.py)
- 2026-10-15 — **Recipe Finder** (Projects) — [2026-10-15_recipe_finder.py](Projects/2026-10-15_recipe_finder.py)
- 2026-10-14 — **Habit Tracker** (Projects) — [2026-10-14_habit_tracker.py](Projects/2026-10-14_habit_tracker.py)
- 2026-10-13 — **Personal Budget Planner** (Projects) — [2026-10-13_personal_budget_planner.py](Projects/2026-10-13_personal_budget_planner.py)
- 2026-10-12 — **IP Address Lookup Tool** (Networking) — [2026-10-12_ip_address_lookup_tool.py](Networking/2026-10-12_ip_address_lookup_tool.py)
- 2026-10-11 — **Simple Chat Server** (Networking) — [2026-10-11_simple_chat_server.py](Networking/2026-10-11_simple_chat_server.py)
- 2026-10-10 — **System Info Reporter** (Automation) — [2026-10-10_system_info_reporter.py](Automation/2026-10-10_system_info_reporter.py)
- 2026-10-09 — **Automated Report Generator** (Automation) — [2026-10-09_automated_report_generator.py](Automation/2026-10-09_automated_report_generator.py)
- 2026-10-08 — **Log File Analyzer** (File) — [2026-10-08_log_file_analyzer.py](File/2026-10-08_log_file_analyzer.py)
- 2026-10-07 — **File Compression Tool** (File) — [2026-10-07_file_compression_tool.py](File/2026-10-07_file_compression_tool.py)
- 2026-10-06 — **Barcode Generator** (Utilities) — [2026-10-06_barcode_generator.py](Utilities/2026-10-06_barcode_generator.py)
- 2026-10-05 — **Random Password Vault** (Utilities) — [2026-10-05_random_password_vault.py](Utilities/2026-10-05_random_password_vault.py)
- 2026-10-04 — **CLI Pomodoro Timer** (CLI) — [2026-10-04_cli_pomodoro_timer.py](CLI/2026-10-04_cli_pomodoro_timer.py)
- 2026-10-03 — **CLI Weather Dashboard** (CLI) — [2026-10-03_cli_weather_dashboard.py](CLI/2026-10-03_cli_weather_dashboard.py)
- 2026-10-02 — **RSS Feed Reader** (Web) — [2026-10-02_rss_feed_reader.py](Web/2026-10-02_rss_feed_reader.py)
- 2026-10-01 — **Link Checker** (Web) — [2026-10-01_link_checker.py](Web/2026-10-01_link_checker.py)
- 2026-09-30 — **Random Joke Fetcher** (API) — [2026-09-30_random_joke_fetcher.py](API/2026-09-30_random_joke_fetcher.py)
- 2026-09-29 — **GitHub Repo Stats Fetcher** (API) — [2026-09-29_github_repo_stats_fetcher.py](API/2026-09-29_github_repo_stats_fetcher.py)
- 2026-09-28 — **News Headlines Fetcher** (API) — [2026-09-28_news_headlines_fetcher.py](API/2026-09-28_news_headlines_fetcher.py)
- 2026-09-27 — **Screenshot Automation** (Automation) — [2026-09-27_screenshot_automation.py](Automation/2026-09-27_screenshot_automation.py)
- 2026-09-26 — **PDF to Text Extractor** (Automation) — [2026-09-26_pdf_to_text_extractor.py](Automation/2026-09-26_pdf_to_text_extractor.py)
- 2026-09-25 — **Speech-to-Text Transcriber** (Utilities) — [2026-09-25_speech_to_text_transcriber.py](Utilities/2026-09-25_speech_to_text_transcriber.py)
- 2026-09-24 — **Text-to-Speech Converter** (Utilities) — [2026-09-24_text_to_speech_converter.py](Utilities/2026-09-24_text_to_speech_converter.py)
- 2026-09-23 — **Batch Image Format Converter** (Image) — [2026-09-23_batch_image_format_converter.py](Image/2026-09-23_batch_image_format_converter.py)
- 2026-09-22 — **Image Watermarking Tool** (Image) — [2026-09-22_image_watermarking_tool.py](Image/2026-09-22_image_watermarking_tool.py)
- 2026-09-20 — **Image to Grayscale Converter** (Image) — [2026-09-20_image_to_grayscale_converter.py](Image/2026-09-20_image_to_grayscale_converter.py)
- 2026-09-19 — **Bandwidth Usage Monitor** (Networking) — [2026-09-19_bandwidth_usage_monitor.py](Networking/2026-09-19_bandwidth_usage_monitor.py)
- 2026-09-18 — **Ping Sweep Tool** (Networking) — [2026-09-18_ping_sweep_tool.py](Networking/2026-09-18_ping_sweep_tool.py)
- 2026-09-16 — **Simple File Encryptor** (Security) — [2026-09-16_simple_file_encryptor.py](Security/2026-09-16_simple_file_encryptor.py)
- 2026-09-14 — **Simple Caesar Cipher** (Security) — [2026-09-14_simple_caesar_cipher.py](Security/2026-09-14_simple_caesar_cipher.py)
- 2026-09-13 — **File Hash Checker** (Security) — [2026-09-13_file_hash_checker.py](Security/2026-09-13_file_hash_checker.py)
- 2026-09-12 — **Password Strength Checker** (Security) — [2026-09-12_password_strength_checker.py](Security/2026-09-12_password_strength_checker.py)
- 2026-09-11 — **JSON as a Database** (Database) — [2026-09-11_json_as_a_database.py](Database/2026-09-11_json_as_a_database.py)
- 2026-09-09 — **SQLite CRUD App** (Database) — [2026-09-09_sqlite_crud_app.py](Database/2026-09-09_sqlite_crud_app.py)
- 2026-09-08 — **Simple Linear Regression** (DataScience) — [2026-09-08_simple_linear_regression.py](DataScience/2026-09-08_simple_linear_regression.py)
- 2026-09-06 — **Data Cleaning Script** (DataScience) — [2026-09-06_data_cleaning_script.py](DataScience/2026-09-06_data_cleaning_script.py)
- 2026-09-04 — **CSV to Chart Plotter** (DataScience) — [2026-09-04_csv_to_chart_plotter.py](DataScience/2026-09-04_csv_to_chart_plotter.py)
- 2026-09-03 — **Chatbot with Rule-Based Responses** (AI) — [2026-09-03_chatbot_with_rule_based_responses.py](AI/2026-09-03_chatbot_with_rule_based_responses.py)
- 2026-09-02 — **Sentiment Analyzer** (AI) — [2026-09-02_sentiment_analyzer.py](AI/2026-09-02_sentiment_analyzer.py)
- 2026-09-01 — **Text Summarizer** (AI) — [2026-09-01_text_summarizer.py](AI/2026-09-01_text_summarizer.py)
- 2026-08-31 — **Tic Tac Toe** (Games) — [2026-08-31_tic_tac_toe.py](Games/2026-08-31_tic_tac_toe.py)
- 2026-08-30 — **Hangman Game** (Games) — [2026-08-30_hangman_game.py](Games/2026-08-30_hangman_game.py)
- 2026-08-29 — **Rock Paper Scissors** (Games) — [2026-08-29_rock_paper_scissors.py](Games/2026-08-29_rock_paper_scissors.py)
- 2026-08-28 — **Number Guessing Game** (Games) — [2026-08-28_number_guessing_game.py](Games/2026-08-28_number_guessing_game.py)
- 2026-08-27 — **To-Do List CLI App** (CLI) — [2026-08-27_to_do_list_cli_app.py](CLI/2026-08-27_to_do_list_cli_app.py)
- 2026-08-26 — **Markdown to HTML Converter** (Utilities) — [2026-08-26_markdown_to_html_converter.py](Utilities/2026-08-26_markdown_to_html_converter.py)
- 2026-08-25 — **Unit Converter** (Utilities) — [2026-08-25_unit_converter.py](Utilities/2026-08-25_unit_converter.py)
- 2026-08-23 — **Directory Tree Printer** (File) — [2026-08-23_directory_tree_printer.py](File/2026-08-23_directory_tree_printer.py)
- 2026-08-22 — **Automated Backup Script** (Automation) — [2026-08-22_automated_backup_script.py](Automation/2026-08-22_automated_backup_script.py)
- 2026-08-20 — **Email Sender** (Automation) — [2026-08-20_email_sender.py](Automation/2026-08-20_email_sender.py)
- 2026-08-19 — **Simple Web Scraper** (Web) — [2026-08-19_simple_web_scraper.py](Web/2026-08-19_simple_web_scraper.py)
- 2026-08-18 — **Website Uptime Checker** (Web) — [2026-08-18_website_uptime_checker.py](Web/2026-08-18_website_uptime_checker.py)
- 2026-08-17 — **Currency Converter** (API) — [2026-08-17_currency_converter.py](API/2026-08-17_currency_converter.py)
- 2026-08-15 — **Simple HTTP Server** (Networking) — [2026-08-15_simple_http_server.py](Networking/2026-08-15_simple_http_server.py)
- 2026-08-14 — **Port Scanner** (Networking) — [2026-08-14_port_scanner.py](Networking/2026-08-14_port_scanner.py)
- 2026-08-13 — **Bulk File Renamer** (Automation) — [2026-08-13_bulk_file_renamer.py](Automation/2026-08-13_bulk_file_renamer.py)
- 2026-08-12 — **Clipboard Manager** (Automation) — [2026-08-12_clipboard_manager.py](Automation/2026-08-12_clipboard_manager.py)
- 2026-08-11 — **Duplicate File Finder** (File) — [2026-08-11_duplicate_file_finder.py](File/2026-08-11_duplicate_file_finder.py)
- 2026-08-10 — **File Organizer by Extension** (File) — [2026-08-10_file_organizer_by_extension.py](File/2026-08-10_file_organizer_by_extension.py)
- 2026-08-10 — **CSV Reader and Analyzer** (File) — [2026-08-10_csv_reader_and_analyzer.py](File/2026-08-10_csv_reader_and_analyzer.py)
- 2026-08-09 — **JSON Formatter** (Utilities) — [2026-08-09_json_formatter.py](Utilities/2026-08-09_json_formatter.py)
- 2026-08-08 — **Command Line Calculator** (CLI) — [2026-08-08_command_line_calculator.py](CLI/2026-08-08_command_line_calculator.py)
- 2026-08-07 — **Expense Tracker** (Utilities) — [2026-08-07_expense_tracker.py](Utilities/2026-08-07_expense_tracker.py)
- 2026-08-06 — **Image Resizer** (Image) — [2026-08-06_image_resizer.py](Image/2026-08-06_image_resizer.py)
- 2026-08-05 — **PDF Merger** (File) — [2026-08-05_pdf_merger.py](File/2026-08-05_pdf_merger.py)
- 2026-08-04 — **Weather API Client** (API) — [2026-08-04_weather_api_client.py](API/2026-08-04_weather_api_client.py)
- 2026-08-04 — **QR Code Generator** (Utilities) — [2026-08-04_qr_code_generator.py](Utilities/2026-08-04_qr_code_generator.py)
- 2026-08-04 — **Password Generator** (Security) — [2026-08-04_password_generator.py](Security/2026-08-04_password_generator.py)
<!-- LATEST_SCRIPTS_END -->
