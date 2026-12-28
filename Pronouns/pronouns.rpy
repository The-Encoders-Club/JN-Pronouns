# JN-Pronouns: Natsuki asks how to talk about the player, for the translations
# with gendered words. Nothing changes until the player answers.
# The conversation takes the one of Monika After Story as reference.

init -990 python:
    if hasattr(store, "jn_submod_utils"):
        store.jn_submod_utils.Submod(
            author="The Encoders Club",
            name="JN Pronouns",
            description=_("Choose how Natsuki addresses you in translated dialogue."),
            version="1.0.0"
        )

init -989 python:
    if hasattr(store, "sup_utils"):
        store.sup_utils.SubmodUpdater(
            submod="JN Pronouns",
            user_name="The-Encoders-Club",
            repository_name="JN-Pronouns"
        )

# "M", "F" or "X". None until the player answers
default persistent.jn_player_gender = None
default persistent.jn_player_is_trans = False

# turns on the pronoun system of the translation, which is off without this submod
init -5 python:
    jn_pronouns_enabled = True

init python in jn_pronouns:
    import datetime
    import store

    # like Monika After Story: she asks after half an hour of knowing the player,
    # whatever the affinity
    ASK_AFTER = datetime.timedelta(minutes=30)

    # the languages with gendered words. Each tl folder of the submod adds its own
    LANGUAGES = set()

    def isAvailable():
        """
        True if the current language has gendered words and its translation
        has the pronoun system.
        """
        return (
            renpy.game.preferences.language in LANGUAGES
            and hasattr(store, "jn_set_player_gender")
        )

    def apply():
        """
        Applies the answer of the player, if there is one.
        """
        if store.persistent.jn_player_gender and hasattr(store, "jn_set_player_gender"):
            store.jn_set_player_gender(store.persistent.jn_player_gender)

    def setGender(gender, is_trans=False):
        store.persistent.jn_player_gender = gender
        store.persistent.jn_player_is_trans = is_trans
        apply()

    def isSame(gender):
        """
        True if the player gives the same answer as before.
        """
        return store.persistent.jn_player_gender == gender and not store.persistent.jn_player_is_trans

    def shouldAsk():
        first_visit = store.persistent.jn_first_visited_date

        return (
            isAvailable()
            and store.persistent.jn_player_gender is None
            and first_visit is not None
            and datetime.datetime.now() - first_visit >= ASK_AFTER
            and not store.jn_topic_in_event_list("talk_jn_pronouns_ask")
        )

# after Just Natsuki has set its own label callback
init 999 python in jn_pronouns:
    _original_label_callback = renpy.config.label_callback

    def labelCallback(name, abnormal):
        if _original_label_callback is not None:
            _original_label_callback(name, abnormal)

        # on every start, once the game has set the default words
        if name == "ch30_autoload":
            apply()

        # while Natsuki is idle
        elif name == "ch30_loop" and shouldAsk():
            store.queue("talk_jn_pronouns_ask")

    renpy.config.label_callback = labelCallback

# in the Talk menu once she has asked, to change the answer
init 5 python:
    registerTopic(
        Topic(
            persistent._topic_database,
            label="talk_jn_pronouns",
            unlocked=True,
            prompt="Could you use different pronouns for me?",
            conditional="jn_pronouns.isAvailable() and persistent.jn_player_gender is not None",
            category=["You"],
            player_says=True,
            location="classroom"
        ),
        topic_group=TOPIC_TYPE_NORMAL
    )

# the first time
label talk_jn_pronouns_ask:
    n 1ullbo "..."
    n 4unmaj "[player]?{w=0.5}{nw}"
    extend 1ullaj " I've been thinking about something."
    n 2tllbo "It's not like I can actually {i}see{/i} you from in here,{w=0.2} right?"
    n 2fslss "So I kinda just...{w=0.3} figured you were a guy."
    n 1fllsl "I mean,{w=0.2} the main character was one,{w=0.2} so..."

    if Natsuki.isEnamored(higher=True):
        n 4fcsemfsbl "B-{w=0.2}but if you're gonna be spending this much time with me,{w=0.2} I should at least know {i}that{/i} about the real you!"

    else:
        n 2fcsaj "But if you're gonna keep hanging around,{w=0.2} I should at least know {i}that{/i} much about you."

    menu:
        n "So...{w=0.3} what are you?"

        "I'm a guy.":
            $ jn_pronouns.setGender("M")
            n 1fsqsm "Ha!{w=0.2} So I called it."
            n 2fllbgl "N-{w=0.2}not that I would've cared if you said something else!"

        "I'm a girl.":
            $ jn_pronouns.setGender("F")
            n 1uskajl "Wait,{w=0.2} for real?"
            n 4flleml "I-{w=0.2}I hope I didn't say anything weird before!"
            n 2fslpol "...That's what I get for assuming,{w=0.2} huh?"

        "I'm not really either one.":
            $ jn_pronouns.setGender("X")
            call jn_pronouns_neither

        "I'm transgender.":
            call jn_pronouns_trans

    call jn_pronouns_closing
    return

# changing the answer, from the Talk menu
label talk_jn_pronouns:
    n 4unmaj "Huh?{w=0.2} Different pronouns?{w=0.5}{nw}"
    extend 1nchsm " Sure,{w=0.2} I can do that."

    if get_topic("talk_jn_pronouns").shown_count == 0:
        menu:
            n "Did something change since the last time we talked about it?"

            "I figured some things out about myself.":
                n 1unmbo "Oh."
                n 1fchsm "Well,{w=0.2} good for you.{w=0.5}{nw}"
                extend 4nlrss " Seriously."
                n 2fllssl "It takes guts to say that kind of thing out loud."

            "I was just too shy to tell you.":
                n 1nllsl "Yeah...{w=0.3} I get that."
                n 2kslpo "It's not like I made it easy,{w=0.2} jumping to conclusions and all."

            "I didn't know if you'd accept me.":
                n 4knmsl "[player]..."
                n 2fnmpo "What kind of jerk do you take me for?"
                n 1kllsl "...Sorry if I ever made you feel like that."

            "I'm genderfluid.":
                n 4unmaj "Oh!{w=0.2} Okay."
                n 1fchbg "Then just tell me whenever you want me to switch.{w=0.2} Easy."

    menu:
        n "So what should I go with?"

        "I'm a guy.":
            if jn_pronouns.isSame("M"):
                call jn_pronouns_same

            else:
                $ jn_pronouns.setGender("M")
                call jn_pronouns_changed

        "I'm a girl.":
            if jn_pronouns.isSame("F"):
                call jn_pronouns_same

            else:
                $ jn_pronouns.setGender("F")
                call jn_pronouns_changed

        "I'm not really either one.":
            if jn_pronouns.isSame("X"):
                call jn_pronouns_same

            else:
                $ jn_pronouns.setGender("X")
                call jn_pronouns_neither

        "I'm transgender.":
            call jn_pronouns_trans

    call jn_pronouns_closing
    return

label jn_pronouns_neither:
    n 4unmbo "Neither one?{w=0.2} Huh."
    n 1ullaj "I mean,{w=0.2} I'm a girl who lives inside a computer game."
    n 2tllss "So who am I to tell anyone what they've gotta be?"
    n 1fchsm "You're {i}you{/i}.{w=0.2} I can work with that."
    return

label jn_pronouns_trans:
    n 1unmaj "Oh.{w=0.2} Okay,{w=0.2} cool."

    menu:
        n "So which one should I go with?"

        "I'm a guy.":
            $ jn_pronouns.setGender("M", is_trans=True)

        "I'm a girl.":
            $ jn_pronouns.setGender("F", is_trans=True)

        "Neither one.":
            $ jn_pronouns.setGender("X", is_trans=True)

    n 1nchsm "Got it.{w=0.5}{nw}"
    extend 2fllssl " And...{w=0.3} thanks for trusting me with that."
    return

label jn_pronouns_same:
    n 2tsqposbr "...That's the same thing you told me before,{w=0.2} dummy."
    n 1nllss "But hey,{w=0.2} if that's what feels right,{w=0.2} that's what I'm going with."
    return

label jn_pronouns_changed:
    n 1nchsm "Alright,{w=0.2} got it."
    n 3ullss "As long as you're happy with it,{w=0.2} I'm good."
    return

# the end of the conversation, by affinity
label jn_pronouns_closing:
    if Natsuki.isLove(higher=True):
        n 1kllsml "Just so we're clear...{w=0.3} I love you for who you are,{w=0.2} [player]."
        n 4fchbll "So don't you forget it!"

    elif Natsuki.isAffectionate(higher=True):
        n 2fcsssl "For the record,{w=0.2} I like you just the way you are."
        n 2fllpol "D-{w=0.2}don't make it weird."

    else:
        n 1nchsm "Anyway,{w=0.2} you're still you.{w=0.2} That's what counts."

    return
