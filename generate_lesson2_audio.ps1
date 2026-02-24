Add-Type -AssemblyName System.Speech

$baseDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$audioDir = Join-Path $baseDir "Lessons\audio\lesson2"
$tempDir = Join-Path $audioDir "_temp_wav"

New-Item -ItemType Directory -Path $audioDir -Force | Out-Null
New-Item -ItemType Directory -Path $tempDir -Force | Out-Null

$pairs = [ordered]@{
    "g1_question_order_be.mp3" = "Word order in questions with be. Example: Where are you from?"
    "g1_question_order_present.mp3" = "Word order in questions in the present simple. Example: What do you do on weekends?"
    "g1_imperatives.mp3" = "Imperatives are used for instructions and commands. Example: Open the window."
    "g1_object_pronouns.mp3" = "Object pronouns are me, you, him, her, us and them."
    "g1_saying_date.mp3" = "We say dates with ordinal numbers, for example March the third."

    "g2_can_cant.mp3" = "Can and cant express ability and permission."
    "g2_like_verb_ing.mp3" = "Use like, love and hate plus verb ing, such as I love cooking."
    "g2_review_structures.mp3" = "Review unit seven and eight structures with questions and preferences."
    "g2_short_answers.mp3" = "Short answers are yes I can, no I cant."
    "g2_common_mistakes.mp3" = "Do not say I can to swim. Say I can swim."

    "g3_present_continuous.mp3" = "Present continuous is be plus verb ing for actions happening now."
    "g3_vs_simple_present.mp3" = "Use present continuous for now and simple present for routines."
    "g3_inviting_offering.mp3" = "Useful forms are Would you like and Can I offer you something."
    "g3_question_forms.mp3" = "Question forms include What are you doing and Are they coming."
    "g3_adverbs_frequency.mp3" = "Adverbs of frequency include always, usually, sometimes and never."

    "g4_there_is_are.mp3" = "Use there is for singular and there are for plural."
    "g4_past_be.mp3" = "Past forms of be are was and were."
    "g4_questions_was_were.mp3" = "Questions in past with be are Was she home and Where were you."
    "g4_prepositions_in_on_at.mp3" = "Prepositions in, on and at show time and place."
    "g4_review_9_10.mp3" = "Review units nine and ten with place descriptions and past of be."

    "g5_regular_verbs_past.mp3" = "Regular past verbs usually end in ed, like visited and worked."
    "g5_irregular_get_go_have_do.mp3" = "Irregular forms are got, went, had and did."
    "g5_past_negatives_questions.mp3" = "Use did not for negatives and did for questions in the past simple."
    "g5_asking_directions.mp3" = "Ask for directions with How can I get to and Where is."
    "g5_giving_directions.mp3" = "Give directions with turn left, go straight and next to."

    "g6_regular_irregular_review.mp3" = "Review regular and irregular verbs in the simple past."
    "g6_past_review.mp3" = "Review past forms in affirmative, negative and questions."
    "g6_story_sequence.mp3" = "Use sequence words to tell past events clearly."
    "g6_final_check.mp3" = "Final check of grammar topics in units eleven and twelve."
    "g6_common_corrections.mp3" = "Correct common mistakes in simple past usage."

    "v1_go_out.mp3" = "go out"
    "v1_watch_tv.mp3" = "watch TV"
    "v1_comedy.mp3" = "comedy"
    "v1_action_movie.mp3" = "action movie"
    "v1_january.mp3" = "January"
    "v1_first.mp3" = "first"

    "v2_do_exercise.mp3" = "do exercise"
    "v2_go_shopping.mp3" = "go shopping"
    "v2_clean_house.mp3" = "clean the house"
    "v2_play_chess.mp3" = "play chess"
    "v2_meet_friends.mp3" = "meet friends"
    "v2_cook_dinner.mp3" = "cook dinner"

    "v3_book_hotel.mp3" = "book a hotel"
    "v3_catch_train.mp3" = "catch a train"
    "v3_jacket.mp3" = "jacket"
    "v3_jeans.mp3" = "jeans"
    "v3_would_you_like.mp3" = "Would you like"
    "v3_can_i_help_you.mp3" = "Can I help you"

    "v4_hotel_room.mp3" = "hotel room"
    "v4_reception_desk.mp3" = "reception desk"
    "v4_in.mp3" = "in"
    "v4_on.mp3" = "on"
    "v4_under.mp3" = "under"
    "v4_at.mp3" = "at"

    "v5_visited.mp3" = "visited"
    "v5_got_up.mp3" = "got up"
    "v5_had_breakfast.mp3" = "had breakfast"
    "v5_turn_left.mp3" = "turn left"
    "v5_go_straight.mp3" = "go straight"
    "v5_next_to.mp3" = "next to"

    "v6_went.mp3" = "went"
    "v6_saw.mp3" = "saw"
    "v6_took.mp3" = "took"
    "v6_bought.mp3" = "bought"
    "v6_yesterday.mp3" = "yesterday"
    "v6_last_weekend.mp3" = "last weekend"
}

$ffmpegPath = (Get-Command ffmpeg -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source)
if (-not $ffmpegPath) {
    $wingetFfmpeg = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
    if ($wingetFfmpeg) {
        $ffmpegPath = $wingetFfmpeg
    }
}
if (-not $ffmpegPath) {
    Write-Host "ffmpeg não encontrado no PATH nem na pasta do WinGet."
    exit 1
}

$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voiceName = "Microsoft Zira Desktop"
$availableVoices = $synth.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name }
if ($availableVoices -contains $voiceName) {
    $synth.SelectVoice($voiceName)
}
$synth.Rate = 0

$total = $pairs.Count
$index = 0

foreach ($entry in $pairs.GetEnumerator()) {
    $index++
    $audioName = $entry.Key
    $text = $entry.Value

    $wavPath = Join-Path $tempDir ([System.IO.Path]::ChangeExtension($audioName, "wav"))
    $mp3Path = Join-Path $audioDir $audioName

    $synth.SetOutputToWaveFile($wavPath)
    $synth.Speak($text)
    $synth.SetOutputToNull()

    & $ffmpegPath -y -loglevel error -i $wavPath -filter:a "atempo=0.8" -codec:a libmp3lame -q:a 4 $mp3Path

    if ($LASTEXITCODE -ne 0) {
        Write-Host "[$index/$total] ERRO -> $audioName"
    } else {
        Write-Host "[$index/$total] OK -> $audioName"
    }
}

$synth.Dispose()
Remove-Item -Path $tempDir -Recurse -Force

Write-Host "Concluído: $total áudios MP3 gerados em $audioDir."
