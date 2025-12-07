#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHOWDHURY-VAI GPT - Advanced AI Assistant
Developed by CHOWDHURY-VAI CYBER TEAM
No API Key Required - Local AI System
"""

import os
import sys
import time
import random
import json
from datetime import datetime
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class ChowdhuryVaiGPT:
    def __init__(self):
        self.language = "English"
        self.model = "Local AI v3.0"
        self.brand_name = "CHOWDHURY-VAI CYBER TEAM"
        
        # Contact Information
        self.contacts = {
            "Telegram ID": "https://t.me/darkvaiadmin",
            "Telegram Channel": "https://t.me/windowspremiumkey",
            "Hacking/Cracking Website": "https://crackyworld.com/",
            "Our Cyber Team": "https://cyberteam.chowdhuryvai.top/"
        }
        
        # Local AI Knowledge Base
        self.knowledge_base = {
            "greetings": [
                "Hello! Welcome to CHOWDHURY-VAI GPT. How can I assist you today?",
                "Hi there! I'm your AI assistant from CHOWDHURY-VAI CYBER TEAM.",
                "Greetings! Ready to help with cybersecurity and tech queries."
            ],
            "cybersecurity": [
                f"Cybersecurity is crucial. {self.brand_name} offers ethical hacking solutions.",
                "For ethical hacking resources, visit our team: https://cyberteam.chowdhuryvai.top/",
                "Learn hacking responsibly. Check our tools at: https://crackyworld.com/"
            ],
            "hacking": [
                "Ethical hacking helps secure systems. Always get proper authorization.",
                f"{self.brand_name} provides ethical hacking education and tools.",
                "Visit https://crackyworld.com/ for educational hacking resources."
            ],
            "tools": [
                "We provide various cybersecurity tools. Visit: https://crackyworld.com/",
                "Check our GitHub for open-source security tools.",
                "Our team develops custom penetration testing tools."
            ],
            "team": [
                f"Join {self.brand_name} - The leading cyber security team!",
                "Our team specializes in ethical hacking and cybersecurity training.",
                "Connect with us: https://cyberteam.chowdhuryvai.top/"
            ],
            "contact": [
                "Telegram Admin: https://t.me/darkvaiadmin",
                "Telegram Channel: https://t.me/windowspremiumkey",
                "Website: https://crackyworld.com/"
            ],
            "programming": [
                "Python is great for cybersecurity scripts and automation.",
                "Learn programming for ethical hacking - it's essential!",
                "We teach Python for cybersecurity in our training programs."
            ],
            "help": [
                "I can help with cybersecurity, hacking tools, programming, and team information.",
                "Ask me about ethical hacking, cybersecurity, or our services.",
                "Need help? Contact our team directly via Telegram."
            ]
        }
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_banner(self):
        """Display the hacker-style banner"""
        self.clear_screen()
        banner = f"""
{Fore.RED}╔══════════════════════════════════════════════════════════════════════════╗
{Fore.RED}║                                                                            ║
{Fore.RED}║  {Fore.GREEN} ██████╗██╗  ██╗ ██████╗ ██╗    ██╗██╗  ██╗██████╗ ██╗   ██╗{Fore.RED}  ║
{Fore.RED}║  {Fore.GREEN}██╔════╝██║  ██║██╔═══██╗██║    ██║██║  ██║██╔══██╗╚██╗ ██╔╝{Fore.RED}  ║
{Fore.RED}║  {Fore.GREEN}██║     ███████║██║   ██║██║ █╗ ██║███████║██║  ██║ ╚████╔╝ {Fore.RED}  ║
{Fore.RED}║  {Fore.GREEN}██║     ██╔══██║██║   ██║██║███╗██║██╔══██║██║  ██║  ╚██╔╝  {Fore.RED}  ║
{Fore.RED}║  {Fore.GREEN}╚██████╗██║  ██║╚██████╔╝╚███╔███╔╝██║  ██║██████╔╝   ██║   {Fore.RED}  ║
{Fore.RED}║  {Fore.GREEN} ╚═════╝╚═╝  ╚═╝ ╚═════╝  ╚══╝╚══╝ ╚═╝  ╚═╝╚═════╝    ╚═╝   {Fore.RED}  ║
{Fore.RED}║                                                                            ║
{Fore.RED}║          {Fore.CYAN}╔══════════════════════════════════════════╗{Fore.RED}           ║
{Fore.RED}║          {Fore.CYAN}║     {Fore.YELLOW}CHOWDHURY-VAI GPT v3.0{Fore.CYAN}           ║{Fore.RED}           ║
{Fore.RED}║          {Fore.CYAN}║   {Fore.MAGENTA}Local AI Cyber Assistant{Fore.CYAN}         ║{Fore.RED}           ║
{Fore.RED}║          {Fore.CYAN}║      {Fore.GREEN}No API Required{Fore.CYAN}              ║{Fore.RED}           ║
{Fore.RED}║          {Fore.CYAN}╚══════════════════════════════════════════╝{Fore.RED}           ║
{Fore.RED}║                                                                            ║
{Fore.RED}║         {Fore.GREEN}░▒▓█ Developed by: {Fore.YELLOW}{self.brand_name}{Fore.RED} █▓▒░         ║
{Fore.RED}║         {Fore.GREEN}For Ethical Hacking & Educational Purposes{Fore.RED}         ║
{Fore.RED}╚══════════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(banner)
    
    def display_contacts(self):
        """Display contact information"""
        print(f"\n{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'CHOWDHURY-VAI CYBER TEAM - CONTACTS'.center(60)}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝{Style.RESET_ALL}\n")
        
        for key, value in self.contacts.items():
            print(f"{Fore.GREEN}▶ {key}: {Fore.CYAN}{value}{Style.RESET_ALL}")
        print()
    
    def display_menu(self):
        """Display main menu"""
        print(f"\n{Fore.YELLOW}[{self.brand_name}] MAIN MENU{Style.RESET_ALL}")
        print(f"{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'SELECT AN OPTION'.center(60)}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 1. Language: {Fore.GREEN}{self.language:<48}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 2. AI Model: {Fore.GREEN}{self.model:<49}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 3. Start AI Chat Session{' '*38}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 4. Show Contact Information{' '*33}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 5. System Information{' '*39}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 6. Tools & Resources{' '*41}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 7. About {self.brand_name}{' '*40}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Style.RESET_ALL} 8. Exit {' '*52}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝{Style.RESET_ALL}")
        print()
    
    def generate_ai_response(self, user_input):
        """Generate AI response based on user input"""
        input_lower = user_input.lower()
        
        # Check for specific keywords and categories
        if any(word in input_lower for word in ['hello', 'hi', 'hey', 'greet']):
            return random.choice(self.knowledge_base['greetings'])
        
        elif any(word in input_lower for word in ['hack', 'hacking', 'hacker', 'pentest']):
            return random.choice(self.knowledge_base['hacking'])
        
        elif any(word in input_lower for word in ['cyber', 'security', 'cybersecurity', 'secure']):
            return random.choice(self.knowledge_base['cybersecurity'])
        
        elif any(word in input_lower for word in ['tool', 'software', 'program', 'utility']):
            return random.choice(self.knowledge_base['tools'])
        
        elif any(word in input_lower for word in ['team', 'group', 'community', 'members']):
            return random.choice(self.knowledge_base['team'])
        
        elif any(word in input_lower for word in ['contact', 'telegram', 'whatsapp', 'email']):
            return random.choice(self.knowledge_base['contact'])
        
        elif any(word in input_lower for word in ['programming', 'code', 'python', 'java', 'c++']):
            return random.choice(self.knowledge_base['programming'])
        
        elif any(word in input_lower for word in ['help', 'assist', 'support', 'guide']):
            return random.choice(self.knowledge_base['help'])
        
        elif any(word in input_lower for word in ['name', 'who are you', 'your name']):
            return f"I am CHOWDHURY-VAI GPT, an AI assistant developed by {self.brand_name}."
        
        elif any(word in input_lower for word in ['time', 'date', 'clock']):
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return f"Current date and time: {current_time}"
        
        elif any(word in input_lower for word in ['website', 'site', 'web', 'link']):
            return f"Visit our websites:\n1. Tools: {self.contacts['Hacking/Cracking Website']}\n2. Team: {self.contacts['Our Cyber Team']}"
        
        elif any(word in input_lower for word in ['thank', 'thanks', 'appreciate']):
            return "You're welcome! For more assistance, contact our team."
        
        elif any(word in input_lower for word in ['bye', 'goodbye', 'exit', 'quit']):
            return "Goodbye! Stay safe and keep learning ethical hacking!"
        
        # Default intelligent response based on question type
        if '?' in user_input:
            if 'how' in input_lower:
                return f"I can guide you on that topic. For detailed instructions, visit {self.contacts['Telegram Channel']}"
            elif 'why' in input_lower:
                return f"That's an important question. Our team can provide expert insights. Contact: {self.contacts['Telegram ID']}"
            elif 'what' in input_lower:
                return f"I can explain that concept. For comprehensive understanding, check {self.contacts['Hacking/Cracking Website']}"
            elif 'where' in input_lower:
                return f"You can find resources at our websites or contact our team for location-specific help."
            elif 'when' in input_lower:
                return f"Timing depends on various factors. Our team can provide schedule information."
            elif 'who' in input_lower:
                return f"Our team consists of cybersecurity experts. Learn more: {self.contacts['Our Cyber Team']}"
        
        # If no specific match, provide a generic intelligent response
        responses = [
            f"I understand you're asking about '{user_input}'. Our team specializes in such topics.",
            f"That's interesting! {self.brand_name} has experience with similar subjects.",
            f"For detailed information about '{user_input}', contact our cybersecurity experts.",
            f"I can help you with that. Check our resources at {self.contacts['Hacking/Cracking Website']}",
            f"Our team has solutions for that. Visit {self.contacts['Our Cyber Team']} for assistance."
        ]
        
        return random.choice(responses)
    
    def start_chat(self):
        """Start chat session with local AI"""
        print(f"\n{Fore.GREEN}╔{'═'*60}╗")
        print(f"{Fore.GREEN}║{Fore.YELLOW}{'CHOWDHURY-VAI GPT CHAT SESSION'.center(60)}{Fore.GREEN}║")
        print(f"{Fore.GREEN}║{Fore.CYAN}{'Local AI - No API Required'.center(60)}{Fore.GREEN}║")
        print(f"{Fore.GREEN}╚{'═'*60}╝{Style.RESET_ALL}")
        
        print(f"\n{Fore.CYAN}AI Model: {Fore.GREEN}{self.model}")
        print(f"{Fore.CYAN}Language: {Fore.GREEN}{self.language}")
        print(f"{Fore.CYAN}Status: {Fore.GREEN}Ready ✓{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}Available Commands:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}/exit      - End chat session")
        print(f"{Fore.GREEN}/clear     - Clear screen")
        print(f"{Fore.GREEN}/menu      - Return to main menu")
        print(f"{Fore.GREEN}/help      - Show help")
        print(f"{Fore.GREEN}/contacts  - Show contact information")
        print(f"{Fore.GREEN}/tools     - Show tools and resources")
        print(f"{Fore.GREEN}/team      - Show team information")
        print(f"{Fore.GREEN}/time      - Show current time")
        
        print(f"\n{Fore.YELLOW}Start chatting with CHOWDHURY-VAI GPT:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═'*60}{Style.RESET_ALL}")
        
        chat_count = 0
        
        while True:
            try:
                user_input = input(f"\n{Fore.GREEN}You{Fore.WHITE}: {Style.RESET_ALL}").strip()
                
                if not user_input:
                    continue
                
                # Check for commands
                if user_input.lower() == '/exit':
                    print(f"\n{Fore.YELLOW}Ending chat session...{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}Total messages exchanged: {chat_count}{Style.RESET_ALL}")
                    break
                    
                elif user_input.lower() == '/clear':
                    self.clear_screen()
                    self.display_banner()
                    print(f"{Fore.GREEN}Chat session resumed...{Style.RESET_ALL}")
                    continue
                    
                elif user_input.lower() == '/menu':
                    print(f"\n{Fore.YELLOW}Returning to main menu...{Style.RESET_ALL}")
                    break
                    
                elif user_input.lower() == '/help':
                    print(f"\n{Fore.YELLOW}Help Topics:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}• Ask about cybersecurity, hacking, programming")
                    print(f"{Fore.GREEN}• Inquire about our tools and services")
                    print(f"{Fore.GREEN}• Get contact information")
                    print(f"{Fore.GREEN}• Learn about our team")
                    print(f"{Fore.GREEN}• Use commands for quick actions")
                    continue
                    
                elif user_input.lower() == '/contacts':
                    self.display_contacts()
                    continue
                    
                elif user_input.lower() == '/tools':
                    print(f"\n{Fore.YELLOW}Our Tools & Resources:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}1. Hacking Tools: {self.contacts['Hacking/Cracking Website']}")
                    print(f"{Fore.GREEN}2. Cyber Team Portal: {self.contacts['Our Cyber Team']}")
                    print(f"{Fore.GREEN}3. Telegram Community: {self.contacts['Telegram Channel']}")
                    continue
                    
                elif user_input.lower() == '/team':
                    print(f"\n{Fore.YELLOW}{self.brand_name}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}We are a professional cybersecurity team specializing in:")
                    print(f"{Fore.CYAN}• Ethical Hacking Training")
                    print(f"{Fore.CYAN}• Penetration Testing")
                    print(f"{Fore.CYAN}• Cybersecurity Consulting")
                    print(f"{Fore.CYAN}• Tool Development")
                    print(f"{Fore.GREEN}Join us: {self.contacts['Our Cyber Team']}")
                    continue
                    
                elif user_input.lower() == '/time':
                    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    print(f"\n{Fore.YELLOW}Current Time: {Fore.GREEN}{current_time}{Style.RESET_ALL}")
                    continue
                
                # Process AI response
                print(f"\n{Fore.CYAN}AI{Fore.WHITE}: {Fore.YELLOW}Processing...{Style.RESET_ALL}")
                time.sleep(0.5)  # Simulate thinking
                
                response = self.generate_ai_response(user_input)
                
                # Format and display response
                print(f"\n{Fore.CYAN}CHOWDHURY-VAI GPT{Fore.WHITE}: {response}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")
                
                chat_count += 1
                
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Chat session interrupted.{Style.RESET_ALL}")
                break
    
    def show_system_info(self):
        """Display system information"""
        print(f"\n{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'SYSTEM INFORMATION'.center(60)}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}Application: {Fore.CYAN}CHOWDHURY-VAI GPT v3.0")
        print(f"{Fore.GREEN}Developer: {Fore.CYAN}{self.brand_name}")
        print(f"{Fore.GREEN}AI Model: {Fore.CYAN}{self.model}")
        print(f"{Fore.GREEN}Language: {Fore.CYAN}{self.language}")
        print(f"{Fore.GREEN}Python Version: {Fore.CYAN}{sys.version.split()[0]}")
        print(f"{Fore.GREEN}Platform: {Fore.CYAN}{sys.platform}")
        print(f"{Fore.GREEN}AI Type: {Fore.CYAN}Local - No API Required")
        print(f"{Fore.GREEN}Knowledge Base: {Fore.CYAN}Cybersecurity Focused")
        
        print(f"\n{Fore.YELLOW}Features:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}✓ Local AI Processing")
        print(f"{Fore.GREEN}✓ No Internet Required")
        print(f"{Fore.GREEN}✓ No API Key Needed")
        print(f"{Fore.GREEN}✓ Instant Responses")
        print(f"{Fore.GREEN}✓ Cybersecurity Focus")
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def show_tools_resources(self):
        """Display tools and resources"""
        print(f"\n{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'TOOLS & RESOURCES'.center(60)}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}Available Tools:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. Penetration Testing Tools")
        print(f"{Fore.CYAN}   • Network Scanners")
        print(f"{Fore.CYAN}   • Vulnerability Scanners")
        print(f"{Fore.CYAN}   • Password Crackers")
        
        print(f"\n{Fore.GREEN}2. Cybersecurity Resources")
        print(f"{Fore.CYAN}   • Tutorials & Guides")
        print(f"{Fore.CYAN}   • Security Templates")
        print(f"{Fore.CYAN}   • Best Practices")
        
        print(f"\n{Fore.GREEN}3. Development Tools")
        print(f"{Fore.CYAN}   • Python Scripts")
        print(f"{Fore.CYAN}   • Custom Exploits")
        print(f"{Fore.CYAN}   • Security Plugins")
        
        print(f"\n{Fore.YELLOW}Access Links:{Style.RESET_ALL}")
        for key, value in self.contacts.items():
            print(f"{Fore.GREEN}• {key}: {Fore.CYAN}{value}{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}Note:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}All tools are for educational and authorized testing only.")
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def show_about(self):
        """Display about information"""
        print(f"\n{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'ABOUT CHOWDHURY-VAI CYBER TEAM'.center(60)}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}{self.brand_name}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}We are a professional cybersecurity team dedicated to:")
        
        print(f"\n{Fore.CYAN}Our Mission:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}• Provide ethical hacking education")
        print(f"{Fore.GREEN}• Develop cybersecurity tools")
        print(f"{Fore.GREEN}• Offer security consulting services")
        print(f"{Fore.GREEN}• Build a strong cybersecurity community")
        
        print(f"\n{Fore.CYAN}Our Values:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}• Ethical Conduct")
        print(f"{Fore.GREEN}• Knowledge Sharing")
        print(f"{Fore.GREEN}• Innovation")
        print(f"{Fore.GREEN}• Community Support")
        
        print(f"\n{Fore.CYAN}Services:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. Penetration Testing")
        print(f"{Fore.GREEN}2. Security Audits")
        print(f"{Fore.GREEN}3. Ethical Hacking Training")
        print(f"{Fore.GREEN}4. Tool Development")
        print(f"{Fore.GREEN}5. Security Consulting")
        
        print(f"\n{Fore.CYAN}Contact Us:{Style.RESET_ALL}")
        for key, value in self.contacts.items():
            print(f"{Fore.GREEN}{key}: {Fore.CYAN}{value}{Style.RESET_ALL}")
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def run(self):
        """Main application loop"""
        self.clear_screen()
        self.display_banner()
        
        while True:
            try:
                self.display_menu()
                choice = input(f"\n{Fore.YELLOW}[{self.brand_name}] Select option (1-8): {Style.RESET_ALL}").strip()
                
                if choice == '1':
                    print(f"\n{Fore.CYAN}Current Language: {Fore.GREEN}{self.language}{Style.RESET_ALL}")
                    new_lang = input(f"\n{Fore.CYAN}Enter new language: {Style.RESET_ALL}").strip()
                    if new_lang:
                        self.language = new_lang
                        print(f"\n{Fore.GREEN}✓ Language updated to: {self.language}{Style.RESET_ALL}")
                    else:
                        print(f"\n{Fore.YELLOW}⚠ Language not changed{Style.RESET_ALL}")
                
                elif choice == '2':
                    print(f"\n{Fore.CYAN}Current AI Model: {Fore.GREEN}{self.model}{Style.RESET_ALL}")
                    print(f"\n{Fore.YELLOW}Available Models:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}1. Local AI v3.0 (Current)")
                    print(f"{Fore.GREEN}2. Cyber Assistant Pro")
                    print(f"{Fore.GREEN}3. Ethical Hacking Expert")
                    
                    model_choice = input(f"\n{Fore.CYAN}Select model (1-3): {Style.RESET_ALL}").strip()
                    
                    if model_choice == '1':
                        self.model = "Local AI v3.0"
                    elif model_choice == '2':
                        self.model = "Cyber Assistant Pro"
                    elif model_choice == '3':
                        self.model = "Ethical Hacking Expert"
                    else:
                        print(f"\n{Fore.RED}✗ Invalid choice{Style.RESET_ALL}")
                        continue
                    
                    print(f"\n{Fore.GREEN}✓ AI Model updated to: {self.model}{Style.RESET_ALL}")
                
                elif choice == '3':
                    self.start_chat()
                    self.clear_screen()
                    self.display_banner()
                
                elif choice == '4':
                    self.clear_screen()
                    self.display_banner()
                    self.display_contacts()
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                    self.clear_screen()
                    self.display_banner()
                
                elif choice == '5':
                    self.clear_screen()
                    self.display_banner()
                    self.show_system_info()
                    self.clear_screen()
                    self.display_banner()
                
                elif choice == '6':
                    self.clear_screen()
                    self.display_banner()
                    self.show_tools_resources()
                    self.clear_screen()
                    self.display_banner()
                
                elif choice == '7':
                    self.clear_screen()
                    self.display_banner()
                    self.show_about()
                    self.clear_screen()
                    self.display_banner()
                
                elif choice == '8':
                    print(f"\n{Fore.YELLOW}Thank you for using CHOWDHURY-VAI GPT!{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{'═'*60}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}Developed by: {Fore.YELLOW}{self.brand_name}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{'═'*60}{Style.RESET_ALL}")
                    
                    for key, value in self.contacts.items():
                        print(f"{Fore.GREEN}{key}: {Fore.CYAN}{value}{Style.RESET_ALL}")
                    
                    print(f"\n{Fore.RED}Exiting... Stay Secure!{Style.RESET_ALL}")
                    time.sleep(2)
                    self.clear_screen()
                    break
                
                else:
                    print(f"\n{Fore.RED}✗ Invalid choice! Please select 1-8{Style.RESET_ALL}")
                    time.sleep(1)
                
                # Clear screen and show banner after each operation
                self.clear_screen()
                self.display_banner()
                
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Exiting...{Style.RESET_ALL}")
                time.sleep(1)
                self.clear_screen()
                break
            except Exception as e:
                print(f"\n{Fore.RED}Error: {e}{Style.RESET_ALL}")
                time.sleep(2)
                self.clear_screen()
                self.display_banner()

def main():
    """Main function"""
    try:
        print(f"{Fore.YELLOW}Starting CHOWDHURY-VAI GPT (Local AI)...{Style.RESET_ALL}")
        time.sleep(1)
        
        app = ChowdhuryVaiGPT()
        app.run()
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Program terminated by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Fatal Error: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()
