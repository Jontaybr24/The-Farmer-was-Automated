closet = [Hats.Brown_Hat, Hats.Cactus_Hat, Hats.Carrot_Hat, 
Hats.Gold_Hat, Hats.Golden_Cactus_Hat, Hats.Gray_Hat, Hats.Green_Hat, 
Hats.Pumpkin_Hat, Hats.Purple_Hat, Hats.Straw_Hat, Hats.Sunflower_Hat, 
Hats.The_Farmers_Remains, Hats.Traffic_Cone, Hats.Tree_Hat, Hats.Wizard_Hat,
Hats.Traffic_Cone_Stack, Hats.Top_Hat]
def dress():
	i = random() * len(closet) // 1
	change_hat(closet[i])