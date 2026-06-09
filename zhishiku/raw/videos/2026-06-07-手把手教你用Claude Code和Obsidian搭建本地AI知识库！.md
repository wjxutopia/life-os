---
title: "手把手教你用Claude Code和Obsidian搭建本地AI知识库！"
url: "https://www.bilibili.com/video/BV19dGb66ERy?spm_id_from=333.788.recommend_more_video.0&trackid=web_related_0.router-related-2479604-tn27s.1780767292758.173&vd_source=5e814860fa46c59a6841df8c9a979c7a"
bvid: "BV19dGb66ERy"
cid: "38532940374"
author: "我是阿众"
upload_date: "2026-05-22"
subtitle_lang: "English"
created: "2026-06-07"
tags: ["clippings", "bilibili"]
---

<iframe src="https://player.bilibili.com/player.html?aid=116618579412014&bvid=BV19dGb66ERy&cid=38532940374&page=1&autoplay=0" scrolling="no" border="0" frameborder="no" framespacing="0" allow="fullscreen; picture-in-picture" allowfullscreen="true" style="height:100%;width:100%; aspect-ratio: 16 / 9;"> </iframe>

## 字幕

`00:00` Even though Claude Code has 'Code' in its name,
`00:02` it's not just an AI tool for programming.
`00:03` Its best use for regular folks
`00:05` is actually building a local AI knowledge base.
`00:07` Because not everyone needs to code,
`00:09` but most people have a need
`00:10` to organize their notes and materials.
`00:12` A while back, AI guru Karpathy posted on GitHub
`00:14` a methodology he created
`00:15` for setting up a local AI knowledge base.
`00:18` After its release, it quickly blew up within the AI community,
`00:20` both here and abroad.
`00:21` In this video,
`00:21` I'll be providing a practical guide
`00:23` based on this methodology.
`00:24` I'll walk you through, step by step,
`00:26` how to set up an AI knowledge base system
`00:27` on your own computer,
`00:28` just like Karpathy's.
`00:29` I'll also show you
`00:30` how to use Claude Code
`00:31` to manage your knowledge base
`00:32` in a completely offline environment,
`00:33` with no internet connection.
`00:35` So please, while you're adding this to your favorites,
`00:36` give it a like to show your support,
`00:38` and if you could follow me, that'd be even better!
`00:39` Oh, by the way, I've also put together a detailed, document
`00:41` version of this video—check the comments section
`00:43` if you need it.
`00:44` First, let's install all the software
`00:45` we need to set up a local AI knowledge base.
`00:47` So, the software we'll need for this is as follows:
`00:51` Claude Code, Obsidian, LM Studio,
`00:52` and the Obsidian Web Clipper browser extension.
`00:55` As for installing Claude Code,
`00:57` I won't go into detail
`00:57` here; you can check out the official installation methods
`00:59` they provide.
`01:00` Whether you're on Windows or Mac,
`01:02` it's basically just a one line command—super simple.
`01:04` Obsidian is a super popular Markdown
`01:06` note taking app right now.
`01:08` Its biggest feature is that
`01:09` all note files are stored locally,
`01:10` making it perfect for housing a local knowledge base.
`01:13` Just head over to the official site
`01:14` to download and install it—it's super straightforward.
`01:15` Also, if you're dealing with sensitive
`01:17` personal or company data,
`01:18` you'll probably need a knowledge base
`01:19` that's completely offline
`01:20` and has no internet connection.
`01:22` For that, you'll need to install LM Studio.
`01:24` What it does is let you download various open source models
`01:26` and run them on your local computer for Claude Code to use.
`01:29` We'll get into how to use it later on.
`01:31` Lastly, we'll also be using a browser plugin from Obsidian
`01:35` called the Obsidian Web Clipper.
`01:37` Its purpose is to let us easily import webpage content
`01:39` into Obsidian
`01:39` with just one click—just head over to the Chrome or Edge
`01:42` browser plugin store
`01:43` and install it.
`01:44` Now that we've covered the software,
`01:45` let's briefly talk about the hardware.
`01:46` If the data you're managing
`01:47` doesn't contain any sensitive information,
`01:48` then the system we're building
`01:50` this time has no special requirements
`01:51` for your computer—any laptop or desktop will do.
`01:53` But if you often need to organize
`01:55` personal or company sensitive data
`01:56` and require a completely offline environment,
`01:58` then there are some specific requirements
`01:59` for your computer's specs.
`02:00` That's because a purely offline environment
`02:02` requires running large models locally,
`02:03` which needs a good amount of RAM and GPU VRAM to load them.
`02:06` For instance, you'll want at least thirty two
`02:07` gigabytes of RAM,
`02:08` and ideally, sixteen gigabytes or more of VRAM.
`02:10` Alternatively, you can get a machine with Unified Memory .
`02:12` For example, this ASUS ProArt PX thirteen laptop
`02:14` I have right here
`02:15` is powered by an AMD Ryzen AI Max
`02:16` x+ three hundred and ninety five processor.
`02:19` Unlike traditional laptops, it uses Unified Memory ,
`02:22` which means the CPU, GPU, and NPU
`02:24` all share the same physical memory
`02:26` and a unified address Space.
`02:28` This eliminates the need to copy data
`02:29` between system memory and VRAM,
`02:30` drastically reducing data interaction latency.
`02:32` Plus, it supports AMD's Variable Memory technology,
`02:34` which lets you customize
`02:35` how memory is allocated right from the driver.
`02:37` For example, this machine has a total of sixty four
`02:39` gigabytes of Unified Memory .
`02:40` I set forty eight gigabytes of that as dedicated VRAM,
`02:42` leaving the remaining sixteen gigabytes
`02:43` for the system to run normally.
`02:45` This way, even running a thirty B model locally will be more than enough. Okay,
`02:49` Next up, let's talk about
`02:50` how to deploy a large language model locally.
`02:51` We've just downloaded LM Studio,
`02:53` and you can search directly within it
`02:55` for any open source models you want to download,
`02:58` like Qwen or DeepSeek, and so on.
`02:59` But with so many models out there, how do we choose?
`03:02` A lot of people just look at the parameter count.
`03:03` Actually, when picking a model,
`03:04` you need to focus on two metrics:
`03:06` first, the quantized model file size,
`03:07` and second, the KV Cache usage for your target context length.
`03:10` To get the model to run smoothly,
`03:12` this formula has to hold true:
`03:13` the model file size
`03:14` plus the KV Cache usage plus runtime overhead
`03:17` must be less than your available VRAM.
`03:19` For example, a thirty B Q four quantized model
`03:21` has a file size of about eighteen to twenty gigs.
`03:23` But if you need it to process
`03:25` a one hundred and twenty eight K context,
`03:27` its KV Cache plus the runtime VRAM overhead ...
`03:29` that can easily chew up another ten plus gigs,
`03:31` bringing the total to at least thirty gigs of available VRAM
`03:34` just to get it running properly.
`03:35` And that's why it's so hard to do this
`03:37` on a regular thin and light laptop.
`03:38` In fact, forget about thin and light
`03:40` laptops—even a top spec rig
`03:41` with a fifty ninety GPU
`03:42` usually only has twenty four gigs of VRAM.
`03:44` Faced with this kind of demand
`03:45` that can easily eat up thirty gigabytes of VRAM,
`03:47` it has to resort to memory offload—basically,
`03:49` borrowing system RAM to force it to run.
`03:51` But once the VRAM can't handle it
`03:52` and has to pull data from elsewhere,
`03:54` the token generation speed will plummet.
`03:56` But this ASUS ProArt PX thirteen,
`03:57` with its forty eight gigabytes of available VRAM,
`03:59` can not only fit the thirty B model entirely,
`04:01` but also fully run its two hundred K context window
`04:03` at the same time.
`04:04` Only when both of these conditions are met
`04:06` do you have a setup
`04:06` that can truly handle large scale knowledge bases.
`04:08` I remember back when I ran these large models
`04:10` on my old machine,
`04:10` the CPU and GPU would constantly max out and go red hot,
`04:13` spitting out tokens like squeezing toothpaste,
`04:14` and it would lag all the time.
`04:16` But this laptop, powered by an AMD Ryzen processor,
`04:18` not only handles the hardware load with ease,
`04:20` The speed at which it spits out tokens
`04:22` is visibly silky smooth,
`04:23` with zero lag—it's a night and day difference in experience.
`04:25` So, with this hardware as a foundation,
`04:27` I went straight for the Qwen thirty B Q four
`04:29` quantized version—just click download in LM Studio
`04:31` and you're good to go.
`04:32` Once it's downloaded,
`04:33` switch over to the 'Developer' tab on the left
`04:35` and flip on the 'Server' toggle.
`04:36` LM Studio then exposes the local model as an API endpoint,
`04:38` typically at HTTP colon slash slash
`04:40` localhost:twelve thirty four.
`04:41` Remember this address, as we'll need it for the next step.
`04:45` Once the local model is up and running,
`04:46` the next step is to connect Claude Code to it.
`04:48` The process is also super simple.
`04:50` Just find the `.claude` folder in your system's user directory
`04:52` and open up the `settings.json` file inside.
`04:54` Here, we need to change three things.
`04:56` First, the API endpoint—just fill in that LM Studio address
`04:59` we just had.
`05:00` Next up is the auth token—just type in some random letters
`05:03` to fill the spot.
`05:03` Lastly, for the three model fields below,
`05:05` change them all to the model ID you just downloaded.
`05:07` Once that's done, save the file,
`05:09` reopen your terminal, type 'claude',
`05:10` and as long as the interface pops up normally,
`05:12` it means the connection was successful.
`05:13` And you don't need to memorize all this code.
`05:15` I've put the complete configuration template in the docs,
`05:18` so you can just copy, paste, and tweak it as needed.
`05:22` Now, let's cover the final piece of the knowledge base:
`05:24` an Obsidian plugin called Claudian.
`05:26` Since it hasn't been published
`05:27` on the official Obsidian Plugin
`05:28` Market yet,
`05:29` So, you'll need to install the BRAT plugin,
`05:31` which is a utility
`05:32` specifically for installing third party beta plugins.
`05:35` In BRAT, just enter the open source project address
`05:37` for Claude,
`05:37` and it'll automatically install it for you.
`05:39` Lastly, don't forget to head back to the plugin list
`05:41` and enable Claudian.
`05:43` Once installed, what it does is actually quite intuitive:
`05:45` it embeds Claude Code right into Obsidian's sidebar,
`05:48` turning your Obsidian
`05:49` note vault into Claude Code's working directory.
`05:51` It can directly read files, write files,
`05:53` search, and even execute tasks right within it.
`05:55` This perfectly recreates the workflow
`05:57` that Karpathy described.
`05:58` On the left, you have your knowledge base;
`06:00` on the right, the Claude Code assistant.
`06:01` The LLM is modifying your files,
`06:02` and you can watch the results in real time
`06:04` right alongside it.
`06:05` Alright, with that, all the environment setup is complete.
`06:08` Now, let's officially start
`06:09` the knowledge base building process.
`06:10` First, let's create an empty vault in Obsidian,
`06:13` and then just drop the original Andrej Karpathy LLM
`06:15` Wiki article
`06:16` right into it.
`06:17` Then, in Claudian, give Claude Code
`06:19` this command: 'Please do a deep read of this article
`06:21` and initialize my knowledge base
`06:22` based on the methodology within it.'
`06:24` And now for the magic moment—it'll automatically
`06:26` create these core directories
`06:28` for you.
`06:28` The 'raw' folder—basically your inbox—where you'll store
`06:31` all your unprocessed, raw materials.
`06:32` The VK folder—this is the LLM's dedicated domain,
`06:35` where all the generated and categorized pages live.
`06:38` index.md.
`06:38` md is the directory outline for the entire vk folder,
`06:41` and log.md ...
`06:41` log.md is an append only operation log.
`06:43` And what's even cooler
`06:44` is that it automatically extracts the essence of articles
`06:47` and generates a CLAUDE.md file.
`06:48` This is like it wrote itself an employee handbook,
`06:50` which strictly lays out the directory structure,
`06:53` tagging conventions, and rules for bidirectional links.
`06:55` From now on,
`06:56` whenever new data is tossed in, it'll
`06:57` dutifully follow the rules
`06:58` in this manual
`06:59` to get to work.
`07:00` Once this skeleton is built,
`07:01` we can start putting stuff inside.
`07:03` Kaspersky believes that traditional knowledge bases
`07:05` are hard to stick with
`07:06` because humans hate tedious bookkeeping tasks
`07:08` like tagging and indexing.
`07:10` So now, we just focus on feeding it data
`07:11` and let the AI handle the bookkeeping.
`07:13` Hey everyone.
`07:13` Open your browser,
`07:14` find an article you want to save,
`07:15` and click on the Obsidian Web Clipper icon.
`07:18` The article is saved as Markdown in the 'raw' folder—clean,
`07:21` plain text, and completely local.
`07:23` Then, within Claudian, we tell Claude Code
`07:25` that a new article has been added to 'raw'—please process it.
`07:27` Note: in Karpathy's theory,
`07:28` this isn't called 'reading,' it's called 'compiling.'
`07:31` The AI will act like a compiler,
`07:32` turning the raw source materials into structured knowledge
`07:35` within the wiki.
`07:36` It will distill the core of the articles
`07:37` to generate summary pages,
`07:38` and extract the key concepts within them
`07:40` into separate entity pages.
`07:41` and cross reference them using Obsidian's unique bidirectional links.
`07:45` Finally, it updates the index directory
`07:46` and writes the log file.
`07:47` This seamless, hands free series of actions
`07:50` is the system's core 'Ingest' and compilation process.
`07:53` Now that the data's in,
`07:54` let's try querying it—this is where this whole setup
`07:56` absolutely blows
`07:57` traditional RAG out of the water.
`07:58` So, in the chat box, we'll ask it:
`07:59` what's the core argument of this article?
`08:01` And how does it relate to the content
`08:03` already in the knowledge base?
`08:04` Now, watch what Claude Code does:
`08:05` it first opens the index to browse the directory,
`08:08` pinpointing those highly relevant wiki pages
`08:10` and loading them one by one.
`08:11` Finally, it delivers a high quality answer
`08:13` synthesized from your personal database,
`08:15` meticulously citing which original articles it drew from.
`08:17` More importantly,
`08:18` traditional RAG forgets everything after the chat,
`08:19` so next time,
`08:20` you have to start the retrieval process all over again.
`08:22` But with this system,
`08:23` the knowledge compounds—your high quality
`08:25` answer itself gets saved back into the wiki
`08:27` as a new analysis report.
`08:29` This means that with every question you ask,
`08:30` every interaction you have,
`08:32` this knowledge base grows automatically,
`08:33` like a living organism,
`08:34` getting smarter and smarter.
`08:36` Alright, that's all for today.
`08:37` We've successfully implemented
`08:39` Andrej Karpathy's LLM Wiki methodology
`08:40` using Claude Code,
`08:41` Obsidian, and LM Studio—let's do a quick recap.
`08:44` The core of it boils down to three things:
`08:45` first, write up the CLAUDE.md file,
`08:47` basically, setting the rules like in an employee handbook;
`08:49` and second, dumping
`08:50` all the raw materials you've gathered into the 'raw' folder.
`08:53` And finally, just sit back
`08:54` and watch your local AI compile that knowledge into a wiki
`08:56` for you.
`08:57` And since we're talking about
`08:58` advanced local AI agent setups today,
`08:59` I've got some good news to share with you all.
`09:01` AMD recently launched the Ryzen AI Agent
`09:03` Innovation Application Contest.
`09:05` So if you're interested in this kind of AI native workflow,
`09:07` or have even cooler ideas and use cases of your own,
`09:10` I highly recommend
`09:10` giving it a shot—you might just snag a grand prize!
`09:13` I'll drop the sign up link in the comments and description.
`09:15` And as for what's been with us
`09:16` for this whole run today—this local LLM powerhouse—it's
`09:19` this ASUS ProArt PX thirteen right here.
`09:21` Don't let its sleek, slim appearance
`09:22` fool you—it's super convenient
`09:24` for daily carry—but underneath,
`09:26` it's a true AI performance beast.
`09:27` If you have an in depth need for local large language models,
`09:30` I highly recommend checking out its top spec version
`09:31` with one hundred and twenty eight
`09:32` gigabytes of Unified Memory ,
`09:33` which can allocate a ridiculously huge VRAM pool.
`09:35` Running hundred billion parameter models
`09:37` is a breeze—definitely one of the most
`09:38` elegant and portable solutions
`09:39` for running large local models right now.
`09:41` If this video was helpful,
`09:42` don't forget to like, follow, and show some support!
`09:44` I'm Ah Zhong,
`09:45` see you next time!