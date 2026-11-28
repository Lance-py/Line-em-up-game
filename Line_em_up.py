import customtkinter as ctk
from PIL import Image
from CTkMessagebox import CTkMessagebox
import pygame
import random
import sys
import os

pygame.mixer.init()

def resource_path(relative_path):
    """ Get the absolute path to an asset, matching both development and PyInstaller runtime """
    try:
        # PyInstaller extracts bundled files into a temporary folder called _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


#fonts
fonts=["Arial","Helvetica","Trebuchet MS","Consolas","Futura","Courier New","Georgia","Menlo"]
font="Arial"
main_text_list=[]
        

#themes
tokyo_night=["#1A1B26","#24283B","#C0CAF5","#2F354F","#3D4566","#F7768E","#7AA2F7"]
cyber_punk=["#0D0E15","#161925","#FFFFFF","#1F2336","#1F2336","#FF007F","#00F0FF"]
retro_matrix=["#0F1712","#1C2E24","#FFFFFF","#253E30","#325441","#80F3A4","#34B267"]
vintage_coffee=["#231F20","#3D3536","#F4F1DE","#4E4445","#635758","#E07A5F","#F4A261"]
deep_amethyst=["#0B0914","#1A162B","#E8DBFF","#272140","#39315C","#D113FC","#3F5EFB"]
synthwave_sunset=["#241429","#3B1B47","#FFFFFF","#4D225E","#6B3085","#FF007F","#FFD700"]
nordic_frost=["#1E222A","#282C34","#ECEFF4","#3B4252","#4C566A","#81A1C1","#8FBCBB"]
desert_mirage=["#1A1615","#2A2421","#F5EBE6","#3D332E","#54463F","#E07A5F","#3D9A8B"]
imperial_gold=["#0B0C10","#1F2128","#000000","#2E303A","#454857","#D4AF37","#C0C0C0"]
theme=cyber_punk
#background=0
#border colour=1
#text=2
#btn=3
#btn_hover=4
#player1=5
#player2=6

#sounds
audio_enabled=True
button_click=pygame.mixer.Sound(resource_path("click.wav"))
victory=pygame.mixer.Sound(resource_path("victory_fanfare.wav"))
confirm=pygame.mixer.Sound(resource_path("alert.wav"))
small_row=pygame.mixer.Sound(resource_path("row_clear.wav"))
background_music=pygame.mixer.music.load(resource_path("game_bgm.mp3"))

def play_click_audio():
    if audio_enabled==True:
        pygame.mixer.Sound.play(button_click)

def play_victory_audio():
    if audio_enabled==True:
        pygame.mixer.Sound.play(victory)

def play_confirm_audio():
    if audio_enabled==True:
        pygame.mixer.Sound.play(confirm)

def play_small_row():
    if audio_enabled==True:
        pygame.mixer.Sound.play(small_row)

def play_big_row():
    if audio_enabled==True:
        pygame.mixer.Sound.play(big_row)

def start_music():
    if audio_enabled==True:
        pygame.mixer.music.play(-1)

def stop_music():
    pygame.mixer.music.stop()


root=ctk.CTk(fg_color="black")
root.title("Line 'em up v2.0")

try:
    root.state("zoomed")
except:
    root.attributes("-fullscreen", True)



root.grid_columnconfigure((0,1,2),weight=1)
root.grid_rowconfigure((0,1),weight=1)


class OpeningPage(ctk.CTkFrame):
    def __init__(self,master):
        global font, fonts
        super().__init__(master,fg_color=theme[0])
        self.grid_rowconfigure(0,weight=1)
        def change_frame(frame):
            play_click_audio()
            page=frame(mainframe)
            page.grid(row=0,column=0,sticky="nsew",columnspan=3,rowspan=3)

        #logo
        self.GameName=ctk.CTkLabel(self,text="Line 'em Up",text_color=theme[2],font=(font,50),anchor="w")
        self.GameName.grid(row=1,column=0,sticky="ew",ipadx=10,ipady=15,padx=30,pady=30,columnspan=2)
        #play
        self.play=ctk.CTkButton(self,text="Play",font=(font,25),corner_radius=100,command=lambda a=GameModes:change_frame(a),fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.play.grid(row=2,column=0,ipadx=10,ipady=10,padx=30,pady=20)
        #credits
        self.credits=ctk.CTkButton(self,text="Credits",font=(font,25),corner_radius=100,command=lambda b=Credits:change_frame(b),fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.credits.grid(row=3,column=0,ipadx=10,ipady=10,padx=30,pady=20)
        #settings
        self.setting=ctk.CTkButton(self,text="Settings",font=(font,25),corner_radius=100,command=lambda c=Settings:change_frame(c),fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.setting.grid(row=4,column=0,ipadx=10,ipady=10,padx=30,pady=20)
        

class GameModes(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color=theme[0])
        self.grid_columnconfigure((0,1),weight=1)
        self.grid_rowconfigure((2),weight=1)
        #choose game mode
        def switch_frame(frame):
            play_click_audio()
            page=frame(mainframe)
            page.grid(row=0,column=0,sticky="nsew",columnspan=3,rowspan=3)
        #back to opening page
        self.back_page=ctk.CTkFrame(self,fg_color="transparent")
        self.back_page.grid(row=0,column=0,sticky="ew")
        self.back=ctk.CTkButton(self.back_page,text="Back",font=(font,20),fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.back.grid(row=0,column=0,padx=20,pady=20,ipadx=10,ipady=10)
        self.back.configure(command=lambda a=OpeningPage:switch_frame(a))
        #i am ice
        self.label=ctk.CTkLabel(self,text="Choose Game Mode",font=(font,30),text_color=theme[2])
        self.label.grid(row=1,column=0,sticky="ew",columnspan=2,padx=20,pady=20,ipadx=15,ipady=15)
        #option1
        self.button1=ctk.CTkButton(self,text="Human vs Bot",font=(font,25),fg_color="transparent",border_width=5,width=200,height=100,corner_radius=30,text_color=theme[2],border_color=theme[1],hover_color=theme[4])
        self.button1.grid(row=2,column=0,padx=20,pady=20,ipadx=15,ipady=15)
        #option2
        self.button2=ctk.CTkButton(self,text="Human vs Human",font=(font,25),fg_color="transparent",border_width=5,width=200,height=100,corner_radius=30,text_color=theme[2],border_color=theme[1],hover_color=theme[4],command=lambda b=HumanVsHuman:switch_frame(b))
        self.button2.grid(row=2,column=1,padx=20,pady=20,ipadx=15,ipady=15)


class HumanVsHuman(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="transparent")
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure((0,1),weight=1)
        self.first=random.choice(["blue","red"])
        self.turn=self.first
        self.score1=10
        self.score2=10
        #generate buttons function
        self.l10=[0,2,4,6,8,10,12,14,16,18]
        self.l9=[1,3,5,7,9,11,13,15,17]
        self.l8=[2,4,6,8,10,12,14,16]
        self.l7=[3,5,7,9,11,13,15]
        self.l6=[4,6,8,10,12,14]
        self.l5=[5,7,9,11,13]
        self.l4=[6,8,10,12]
        self.l3=[7,9,11]
        self.l2=[8,10]
        self.l1=[9]
        #storage
        self.r10=[]
        self.r9=[]
        self.r8=[]
        self.r7=[]
        self.r6=[]
        self.r5=[]
        self.r4=[]
        self.r3=[]
        self.r2=[]
        self.r1=[]
        self.main_storage=[self.r10,self.r9,self.r8,self.r7,self.r6,self.r5,self.r4,self.r3,self.r2,self.r1]
        #value variables
        self.row1=0
        self.row2=0
        self.row3=0
        self.row4=0
        self.row5=0
        self.row6=0
        self.row7=0
        self.row8=0
        self.row9=0
        self.row10=0
        self.main_representation=[self.row1,self.row2,self.row3,self.row4,self.row5,self.row6,self.row7,self.row8,self.row9,self.row10]
        

        def generate_buttons(number,columns,row,storage,total_storage,main_rep):
            for index in range(number):
                self.button=ctk.CTkButton(self.button_frame,text=number,width=50,height=50,fg_color="transparent",border_width=2,corner_radius=15,text_color=theme[2],hover_color=self.turn,border_color=theme[1],font=(font,13))
                self.button.grid(row=row,column=columns[index])
                storage.append(self.button)
                self.button.configure(command=lambda a=self.button,b=total_storage,c=number,d=main_rep,e=storage:button_pressed(a,b,c,d,e))

        def confirm_change(btn,change,text):
            play_confirm_audio()
            msg=CTkMessagebox(title="confirm ?",message=f"confirm to {text}",icon="question",option_1="yes",option_2="no",justify="center",font=(font,18),bg_color=theme[0],fg_color=theme[1],text_color=theme[2],button_color=theme[3],button_hover_color=theme[4],button_text_color=theme[2])
            response=msg.get()
            if response=="yes":
                btn.configure(command=lambda c=change:Load_Page(c))
                Load_Page(change)
            play_click_audio()


        def Load_Page(frame):
            page=frame(mainframe)
            page.grid(row=0,column=0,sticky="nsew",columnspan=3,rowspan=3)


        def check_for_winner(all_variables):
            global score1,score2,font
            add=0
            for var in all_variables:
                add+=var
            if add==55:
                play_victory_audio()
                if self.score1>self.score2:
                    CTkMessagebox(title="We have a winner",message=f"Red won with {self.score1} points",icon="info",font=(font,18),bg_color=theme[0],fg_color=theme[1],text_color=theme[2],button_color=theme[3],button_hover_color=theme[4],button_text_color=theme[2])
                    play_victory_audio()
                elif self.score2>self.score1:
                    CTkMessagebox(title="We have a winner",message=f"Blue won with {self.score2} points",icon="info",font=(font,18),bg_color=theme[0],fg_color=theme[1],text_color=theme[2],button_color=theme[3],button_hover_color=theme[4],button_text_color=theme[2])
                    play_victory_audio()
                elif self.score1==self.score2:
                    CTkMessagebox(title="We have a hacker",message=f"HOW, i the Admin coded this game in a way that\nonly one person will win, u r hacking",font=(font,18),bg_color=theme[0],fg_color=theme[1],text_color=theme[2],button_color=theme[3],button_hover_color=theme[4],button_text_color=theme[2])
                


        def button_pressed(btn,stored,number,main_rep,row_storage):
            global turn,score1,score2
            current_color=self.turn
            #change button colour
            btn.configure(fg_color=current_color,state="disabled")
            #switch turns
            self.turn="red" if self.turn=="blue" else "blue"
            #configure all the button's hovercolour
            for List in stored:
                for button in List:
                    button.configure(hover_color=self.turn,)
            #get current row's variable
            index=number-1
            #update row's variable
            main_rep[index]+=1
            #check for a win/line up
            if main_rep[index]==number:
                play_small_row()
                for buton in row_storage:
                    buton.configure(fg_color=current_color)
                self.turn="red" if self.turn=="blue" else "blue"
                for l in stored:
                    for b in l:
                        b.configure(hover_color=self.turn)
                if current_color=="red":
                    self.score1+=10*number
                    self.player1_score.configure(text=f"Score\n{self.score1}")
                elif current_color=="blue":
                    self.score2+=10*number
                    self.player2_score.configure(text=f"Score\n{self.score2}")
            check_for_winner(main_rep)
            play_click_audio()

        #player1's frame
        self.frame1=ctk.CTkFrame(self,fg_color=theme[5],border_width=4,width=185,border_color=theme[1])
        self.frame1.grid(row=0,column=0,sticky="nsew",rowspan=2,ipadx=10,ipady=10)
        self.frame1.grid_columnconfigure(1,weight=1)
        self.frame1.grid_propagate(False)

        self.player1_name=ctk.CTkLabel(self.frame1,text="Player 1\n(RED)",font=(font,25),anchor="center",text_color=theme[2])
        self.player1_name.grid(row=0,column=1,ipadx=10,ipady=10,padx=20,pady=20,sticky="nsew",columnspan=2)

        self.player1_score=ctk.CTkLabel(self.frame1,text=f"Score\n{self.score1}",font=(font,25),anchor="center",text_color=theme[2])
        self.player1_score.grid(row=1,column=1,ipadx=10,ipady=10,padx=20,pady=20,sticky="nsew",columnspan=2)

        #buttons frame
        self.button_frame=ctk.CTkFrame(self,fg_color=theme[0])
        self.button_frame.grid(row=0,column=1,sticky="nsew",rowspan=2,ipadx=5)

        """header"""
        self.header=ctk.CTkFrame(self.button_frame,fg_color="transparent",border_width=3,corner_radius=0,height=70,border_color=theme[1])
        self.header.grid(row=0,column=0,sticky="nsew",columnspan=20,pady=5,ipadx=10)
        self.header.grid_propagate(False)

        self.quit=ctk.CTkButton(self.header,text="Quit",font=(font,15),width=100,fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.quit.grid(row=0,column=0,ipadx=10,ipady=10,padx=10,pady=10)
        self.quit.configure(command=lambda a=self.quit,b=OpeningPage,c="Quit":confirm_change(a,b,c))

        self.restart=ctk.CTkButton(self.header,text="Restart",font=(font,15),width=100,fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.restart.grid(row=0,column=1,ipadx=10,ipady=10,padx=10,pady=10)
        self.restart.configure(command=lambda a=self.restart,b=HumanVsHuman,c="Restart":confirm_change(a,b,c))

        #self.undo=ctk.CTkButton(self.header,text="Undo",font=(font,15),width=100,fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        #self.undo.grid(row=0,column=2,ipadx=10,ipady=10,padx=10,pady=10)

        generate_buttons(10,self.l10,1,self.r10,self.main_storage,self.main_representation)
        generate_buttons(9,self.l9,2,self.r9,self.main_storage,self.main_representation)
        generate_buttons(8,self.l8,3,self.r8,self.main_storage,self.main_representation)
        generate_buttons(7,self.l7,4,self.r7,self.main_storage,self.main_representation)
        generate_buttons(6,self.l6,5,self.r6,self.main_storage,self.main_representation)
        generate_buttons(5,self.l5,6,self.r5,self.main_storage,self.main_representation)
        generate_buttons(4,self.l4,7,self.r4,self.main_storage,self.main_representation)
        generate_buttons(3,self.l3,8,self.r3,self.main_storage,self.main_representation)
        generate_buttons(2,self.l2,9,self.r2,self.main_storage,self.main_representation)
        generate_buttons(1,self.l1,10,self.r1,self.main_storage,self.main_representation)


        #player2's frame
        self.frame2=ctk.CTkFrame(self,fg_color=theme[6],border_width=4,width=185,border_color=theme[1])
        self.frame2.grid(row=0,column=2,sticky="nsew",rowspan=2,ipadx=10,ipady=10)
        self.frame2.grid_columnconfigure(1,weight=1)
        self.frame2.grid_propagate(False)

        self.player2_name=ctk.CTkLabel(self.frame2,text="Player 2\n(BLUE)",font=(font,25),anchor="center",text_color=theme[2])
        self.player2_name.grid(row=0,column=1,ipadx=10,ipady=10,padx=20,pady=20,sticky="nsew",columnspan=2)

        self.player2_score=ctk.CTkLabel(self.frame2,text=f"Score\n{self.score2}",font=(font,25),anchor="center",text_color=theme[2])
        self.player2_score.grid(row=1,column=1,ipadx=10,ipady=10,padx=20,pady=20,sticky="nsew",columnspan=2)




class Credits(ctk.CTkScrollableFrame):
    def __init__(self,master):
        super().__init__(master,fg_color=theme[0])
        self.grid_columnconfigure((0,1,2),weight=1)
        def Load_Frame(page):
            play_click_audio()
            frame=page(mainframe)
            frame.grid(row=0,column=0,sticky="nsew",columnspan=5,rowspan=5)

        self.backframe=ctk.CTkFrame(self,fg_color="transparent")
        self.backframe.grid(row=0,column=0,sticky="ew",columnspan=5)
        self.backframe.grid_columnconfigure((1,2,3),weight=1)
        self.back=ctk.CTkButton(self.backframe,text="Back",font=(font,20),fg_color=theme[3],hover_color=theme[4])
        self.back.grid(row=0,column=0,ipadx=10,ipady=10,padx=20,pady=20)
        self.back.configure(command=lambda a=OpeningPage:Load_Frame(a))

        self.title=ctk.CTkLabel(self,text="Game Credits",font=(font,40),text_color=theme[2])
        self.title.grid(row=1,column=1,padx=20,pady=20)

        self.section1=ctk.CTkLabel(self,text="Game Design and Programming\n\nGame creation and code: Lance Muasa (@Bl@ck.Ice) Admin\nEngine/framework: Built using customtkinter and pygame\n\n",font=(font,30),text_color=theme[2],anchor="w")
        self.section1.grid(row=2,column=1,padx=15,pady=15)

        self.section2=ctk.CTkLabel(self,text="Audio and Music\n\nBackground Music: The Ice Caves by BonoboGames\nUI music: sourced from kenney.nl\n\n",text_color=theme[2],font=(font,30))
        self.section2.grid(row=3,column=1,padx=15,pady=15)

        self.section3=ctk.CTkLabel(self,text="Special Thanks\n\nWise Israel (@Trixx): playtester\nEzra Jacob (@Ezra): playtester\nEuell James (@Jader): playtester\nSoraya Alam (@🐇): playtester",text_color=theme[2],font=(font,30))
        self.section3.grid(row=4,column=1,padx=15,pady=15)



class Settings(ctk.CTkFrame):
    def __init__(self,master):
        global font,theme,audio_enabled
        super().__init__(master,fg_color=theme[0])
        self.grid_columnconfigure((0,3),weight=1)

        def switch_frame(frame):
            page=frame(mainframe)
            page.grid(row=0,column=0,sticky="nsew",columnspan=3,rowspan=3)
        
        def save_and_exit():
            global theme,font,audio_enabled
            play_click_audio()
            font=self.font_options.get()
            #handle theme
            if self.scheme_options.get()=="Cyber Punk":
                theme=cyber_punk 
            elif self.scheme_options.get()=="Tokyo Night":
                theme=tokyo_night
            elif self.scheme_options.get()=="Retro Matrix":
                theme=retro_matrix
            elif self.scheme_options.get()=="Vintage Coffee":
                theme=vintage_coffee
            elif self.scheme_options.get()=="Deep Amythyst":
                theme=deep_amethyst
            elif self.scheme_options.get()=="Synthwave Sunset":
                theme=synthwave_sunset
            elif self.scheme_options.get()=="Nordic Frost":
                theme=nordic_frost
            elif self.scheme_options.get()=="Desert Mirage":
                theme=desert_mirage
            elif self.scheme_options.get()=="Imperial Gold":
                theme=imperial_gold
            #handle sound
            if self.audio_config.get()==1:
                self.audio_config.select()
                audio_enabled=True
                start_music()
            elif self.audio_config.get()==0:
                self.audio_config.deselect()
                audio_enabled=False
                stop_music()

            switch_frame(OpeningPage)

        self.label_frame=ctk.CTkFrame(self,fg_color="transparent")
        self.label_frame.grid(row=0,column=0,sticky="ew",columnspan=4)
        self.label_frame.grid_columnconfigure((0,1,2),weight=1)

        self.label=ctk.CTkLabel(self.label_frame,text="Game Settings",font=(font,50),anchor="center",text_color=theme[2])
        self.label.grid(row=0,column=1,sticky="nsew",padx=20,pady=20)

        self.font_label=ctk.CTkLabel(self,text="Font Family",font=(font,40),text_color=theme[2])
        self.font_label.grid(row=2,column=1,ipadx=10,ipady=10,padx=20,pady=20)

        self.font_options=ctk.CTkComboBox(self,width=200,values=["Arial","Arial Black","Trebuchet MS","Segoe Ui","SF Pro","Helvetica","Helvetica Neue","Century","Gothic","Futura","Consolas","Palatino","Linotype","Palatino","Impact","Courier New","Georgia","Menlo"])
        self.font_options.grid(row=2,column=2)

        self.scheme_label=ctk.CTkLabel(self,text="Colour Scheme",font=(font,40),text_color=theme[2])
        self.scheme_label.grid(row=3,column=1,ipadx=10,ipady=10,padx=20,pady=20)

        self.scheme_options=ctk.CTkComboBox(self,width=200,values=["Cyber Punk","Tokyo Night","Retro Matrix","Vintage Coffee","Deep Amythyst","Synthwave Sunset","Nordic Frost","Desert Mirage","Imperial Gold"])
        self.scheme_options.grid(row=3,column=2)

        self.audio_label=ctk.CTkLabel(self,text="Enable Audio",font=(font,40),text_color=theme[2])
        self.audio_label.grid(row=4,column=1,ipadx=10,ipady=10,padx=20,pady=20)

        self.audio_config=ctk.CTkSwitch(self,text="",switch_width=80,switch_height=40)
        self.audio_config.grid(row=4,column=2)

        self.back_frame=ctk.CTkFrame(self,fg_color="transparent")
        self.back_frame.grid(row=5,column=0,sticky="ew",columnspan=5,padx=20,pady=20)
        self.back_frame.grid_columnconfigure((0,1,2),weight=1)

        self.back=ctk.CTkButton(self.back_frame,text="Save and Exit",font=(font,30),corner_radius=60,fg_color=theme[3],hover_color=theme[4],text_color=theme[2])
        self.back.grid(row=0,column=1,ipadx=15,ipady=15,padx=20,pady=20)
        self.back.configure(command=save_and_exit)


        if audio_enabled==True:
            self.audio_config.select()
        else:
            self.audio_config.deselect()








mainframe=ctk.CTkFrame(root,fg_color="black")
mainframe.grid(row=0,column=0,sticky="nsew",columnspan=3,rowspan=2)

mainframe.grid_columnconfigure((0,1),weight=1)
mainframe.grid_rowconfigure((0,1),weight=1)

openpage=OpeningPage(mainframe)
openpage.grid(row=0,column=0,sticky="nsew",columnspan=2,rowspan=2)

start_music()

root.mainloop()
