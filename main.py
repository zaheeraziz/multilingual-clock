"""
Multilingual Clock Application with Pygame
Main entry point

This application displays both digital and analog clocks
with support for multiple languages (English, Arabic, Urdu)
"""
import pygame
import sys
from datetime import datetime
import math
from language_utils import convert_number, get_available_languages, get_translation, reshape_text, get_day_name, get_month_name, reshape_mixed_text

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
FPS = 60

# Colors
BG_COLOR = (26, 37, 47)
HEADER_COLOR = (22, 33, 62)
DIGITAL_BG = (44, 62, 80)
ANALOG_BG = (52, 73, 94)
WHITE = (255, 255, 255)
BLUE = (52, 152, 219)
RED = (231, 76, 60)
DARK = (44, 62, 80)
LIGHT_GRAY = (236, 240, 241)
BUTTON_COLOR = (41, 128, 185)
BUTTON_HOVER = (52, 152, 219)

class Button:
    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.is_hovered = False

    def draw(self, screen):
        color = BUTTON_HOVER if self.is_hovered else BUTTON_COLOR
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 2, border_radius=10)

        text_surface = self.font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False

class MultilinguialClock:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Multilingual Clock")
        self.clock = pygame.time.Clock()
        self.running = True

        # Fonts - create separate font sets for English and Arabic/Urdu
        # English fonts
        self.title_font = pygame.font.SysFont('helvetica', 48)
        self.button_font = pygame.font.SysFont('helvetica', 28)

        self.english_time_font = pygame.font.SysFont('helvetica', 96, bold=True)
        self.english_date_font = pygame.font.SysFont('helvetica', 32)
        self.english_number_font = pygame.font.SysFont('helvetica', 28, bold=True)

        # Arabic/Urdu fonts
        try:
            arabic_font_path = "/System/Library/Fonts/SFArabic.ttf"
            self.arabic_time_font = pygame.font.Font(arabic_font_path, 96)
            self.arabic_date_font = pygame.font.Font(arabic_font_path, 32)
            self.arabic_number_font = pygame.font.Font(arabic_font_path, 28)
        except:
            # Fallback to English fonts if Arabic font not available
            self.arabic_time_font = self.english_time_font
            self.arabic_date_font = self.english_date_font
            self.arabic_number_font = self.english_number_font

        # Language
        self.languages = get_available_languages()
        self.current_language_index = 0
        self.current_language = self.languages[self.current_language_index]

        # Create language buttons
        button_width = 120
        button_spacing = 10
        start_x = SCREEN_WIDTH - (button_width * len(self.languages) + button_spacing * (len(self.languages) - 1)) - 20
        self.language_buttons = []
        for i, lang in enumerate(self.languages):
            x = start_x + i * (button_width + button_spacing)
            button = Button(x, 20, button_width, 40, lang, self.button_font)
            self.language_buttons.append(button)

    def get_fonts(self):
        """Return appropriate fonts based on current language"""
        if self.current_language == 'English':
            return {
                'time': self.english_time_font,
                'date': self.english_date_font,
                'number': self.english_number_font
            }
        else:  # Arabic or Urdu
            return {
                'time': self.arabic_time_font,
                'date': self.arabic_date_font,
                'number': self.arabic_number_font
            }

    def draw_header(self):
        # Header background
        pygame.draw.rect(self.screen, HEADER_COLOR, (0, 0, SCREEN_WIDTH, 80))

        # Title (use appropriate font for current language)
        title_text = "🕐 " + get_translation(self.current_language, 'title')
        title_text = reshape_text(title_text, self.current_language)
        title_font = self.get_fonts()['date']  # Use date font for title
        title = title_font.render(title_text, True, WHITE)
        self.screen.blit(title, (20, 20))

        # Language buttons
        for i, button in enumerate(self.language_buttons):
            if i == self.current_language_index:
                # Highlight selected language
                pygame.draw.rect(self.screen, BLUE, button.rect, border_radius=10)
                pygame.draw.rect(self.screen, WHITE, button.rect, 3, border_radius=10)
            button.draw(self.screen)

    def draw_digital_clock(self):
        # Get appropriate fonts for current language
        fonts = self.get_fonts()

        # Digital clock area
        digital_rect = pygame.Rect(50, 120, 450, 250)
        pygame.draw.rect(self.screen, DIGITAL_BG, digital_rect, border_radius=15)
        pygame.draw.rect(self.screen, BLUE, digital_rect, 3, border_radius=15)

        # Title
        title_text = get_translation(self.current_language, 'digital_clock')
        title_text = reshape_text(title_text, self.current_language)
        title = fonts['date'].render(title_text, True, WHITE)
        title_rect = title.get_rect(center=(digital_rect.centerx, digital_rect.top + 30))
        self.screen.blit(title, title_rect)

        # Get current time
        now = datetime.now()
        time_str = now.strftime('%H:%M:%S')
        converted_time = convert_number(time_str, self.current_language)
        converted_time = reshape_text(converted_time, self.current_language)

        # Draw time
        time_surface = fonts['time'].render(converted_time, True, BLUE)
        time_rect = time_surface.get_rect(center=(digital_rect.centerx, digital_rect.centery))
        self.screen.blit(time_surface, time_rect)

        # Draw date with translated day and month names
        day_name = get_day_name(now.weekday(), self.current_language)
        month_name = get_month_name(now.month - 1, self.current_language)
        day_num = convert_number(now.day, self.current_language)
        year = convert_number(now.year, self.current_language)

        # Use Arabic comma for Arabic and Urdu, Latin comma for English
        comma = "،" if self.current_language in ['Arabic', 'Urdu'] else ","
        date_str = f"{day_name}{comma} {month_name} {day_num}{comma} {year}"
        date_str = reshape_text(date_str, self.current_language)

        date_surface = fonts['date'].render(date_str, True, LIGHT_GRAY)
        date_rect = date_surface.get_rect(center=(digital_rect.centerx, digital_rect.bottom - 40))
        self.screen.blit(date_surface, date_rect)

    def draw_analog_clock(self):
        # Get appropriate fonts for current language
        fonts = self.get_fonts()

        # Analog clock area
        analog_rect = pygame.Rect(550, 120, 400, 400)
        pygame.draw.rect(self.screen, ANALOG_BG, analog_rect, border_radius=15)
        pygame.draw.rect(self.screen, BLUE, analog_rect, 3, border_radius=15)

        # Title
        title_text = get_translation(self.current_language, 'analog_clock')
        title_text = reshape_text(title_text, self.current_language)
        title = fonts['date'].render(title_text, True, WHITE)
        title_rect = title.get_rect(center=(analog_rect.centerx, analog_rect.top + 30))
        self.screen.blit(title, title_rect)

        # Clock circle
        center_x = analog_rect.centerx
        center_y = analog_rect.centery + 20
        radius = 140

        # Draw clock face
        pygame.draw.circle(self.screen, WHITE, (center_x, center_y), radius)
        pygame.draw.circle(self.screen, DARK, (center_x, center_y), radius, 3)

        # Draw hour numbers
        for hour in range(1, 13):
            angle = math.radians(90 - (hour * 30))
            x = center_x + (radius - 25) * math.cos(angle)
            y = center_y - (radius - 25) * math.sin(angle)

            hour_text = convert_number(hour, self.current_language)
            hour_text = reshape_text(hour_text, self.current_language)
            text_surface = fonts['number'].render(hour_text, True, DARK)
            text_rect = text_surface.get_rect(center=(x, y))
            self.screen.blit(text_surface, text_rect)

        # Get current time
        now = datetime.now()
        hour = now.hour % 12
        minute = now.minute
        second = now.second
        millisecond = now.microsecond / 1000000

        # Calculate angles
        second_angle = math.radians(90 - (second + millisecond) * 6)
        minute_angle = math.radians(90 - (minute * 6 + second * 0.1))
        hour_angle = math.radians(90 - (hour * 30 + minute * 0.5))

        # Draw hour hand (thick, short)
        hour_length = radius - 50
        hour_x = center_x + hour_length * math.cos(hour_angle)
        hour_y = center_y - hour_length * math.sin(hour_angle)
        pygame.draw.line(self.screen, DARK, (center_x, center_y), (hour_x, hour_y), 8)

        # Draw minute hand (medium)
        minute_length = radius - 30
        minute_x = center_x + minute_length * math.cos(minute_angle)
        minute_y = center_y - minute_length * math.sin(minute_angle)
        pygame.draw.line(self.screen, BLUE, (center_x, center_y), (minute_x, minute_y), 5)

        # Draw second hand (thin, long, red)
        second_length = radius - 20
        second_x = center_x + second_length * math.cos(second_angle)
        second_y = center_y - second_length * math.sin(second_angle)
        pygame.draw.line(self.screen, RED, (center_x, center_y), (second_x, second_y), 2)

        # Draw center dot
        pygame.draw.circle(self.screen, RED, (center_x, center_y), 8)

    def draw_footer(self):
        # Instructions (use appropriate font and translations for current language)
        fonts = self.get_fonts()
        instruction_keys = ['instruction1', 'instruction2', 'instruction3']

        y_offset = SCREEN_HEIGHT - 120
        for key in instruction_keys:
            instruction = get_translation(self.current_language, key)
            # instruction3 is now in English for all languages, so don't reshape it
            if key == 'instruction3':
                # Use English font for this instruction
                text = self.english_date_font.render(instruction, True, LIGHT_GRAY)
            else:
                instruction = reshape_text(instruction, self.current_language)
                text = fonts['date'].render(instruction, True, LIGHT_GRAY)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 30

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                    self.running = False
                # Number keys for quick language switch
                elif event.key == pygame.K_1:
                    self.current_language_index = 0
                    self.current_language = self.languages[0]
                elif event.key == pygame.K_2 and len(self.languages) > 1:
                    self.current_language_index = 1
                    self.current_language = self.languages[1]
                elif event.key == pygame.K_3 and len(self.languages) > 2:
                    self.current_language_index = 2
                    self.current_language = self.languages[2]

            # Handle button clicks
            for i, button in enumerate(self.language_buttons):
                if button.handle_event(event):
                    self.current_language_index = i
                    self.current_language = self.languages[i]

    def run(self):
        while self.running:
            self.handle_events()

            # Draw everything
            self.screen.fill(BG_COLOR)
            self.draw_header()
            self.draw_digital_clock()
            self.draw_analog_clock()
            self.draw_footer()

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

def main():
    """Main function to start the application"""
    app = MultilinguialClock()
    app.run()

if __name__ == "__main__":
    main()
