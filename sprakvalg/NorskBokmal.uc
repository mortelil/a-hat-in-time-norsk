class NorskBokmal extends GameMod config(Mods);

event OnModLoaded()
{
    HookActorSpawn(class'Hat_HUDMenuSettings', 'NorskSettings');
}

event OnHookedActorSpawn(Object NewActor, Name Identifier)
{
    local Hat_HUDMenuSettings Page;
    if (Identifier != 'NorskSettings') return;
    Page = Hat_HUDMenuSettings(NewActor);
    if (Page != None && Page.MenuGame != None)
        RegisterBokmal(Page.MenuGame);
}

static function RegisterBokmal(Hat_HUDMenuSettings_GameSettings GamePage)
{
    local Hat_SMenuItem_Slider_Combo Selector;
    local SMenuSliderOption Entry;
    local int SectionIndex, ItemIndex, OptionIndex;
    for (SectionIndex = 0; SectionIndex < GamePage.Menus.Length; ++SectionIndex)
    {
        if (Locs(GamePage.Menus[SectionIndex].Name) != "header_singleplayer") continue;
        for (ItemIndex = 0; ItemIndex < GamePage.Menus[SectionIndex].Items.Length; ++ItemIndex)
        {
            Selector = Hat_SMenuItem_Slider_Combo(GamePage.Menus[SectionIndex].Items[ItemIndex]);
            if (Selector == None || Selector.PropertyNames.Length == 0) continue;
            if (Locs(Selector.PropertyNames[0]) != "engine.language") continue;
            for (OptionIndex = 0; OptionIndex < Selector.Options.Length; ++OptionIndex)
            {
                if (Selector.Options[OptionIndex].PropertyValues.Length > 0 &&
                    Locs(Selector.Options[OptionIndex].PropertyValues[0]) == "nob") return;
            }
            Entry.LocalizedDisplayText = "Norsk bokm" $ Chr(229) $ "l";
            Entry.PropertyValues.AddItem("NOB");
            Selector.Options.AddItem(Entry);
            return;
        }
    }
}
