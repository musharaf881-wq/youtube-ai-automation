# Production setup
1. Install Python and FFmpeg (free). Android users can use a suitable Termux installation or edit manually in a mobile editor.
2. Generate a plan with the command in README.
3. Research current topics using YouTube Studio and public search. Record dates and evidence; do not claim guaranteed virality.
4. Obtain real footage from original recordings or licensed sources such as Pexels and Wikimedia Commons. Verify individual asset rights, restrictions and attribution. Do not bypass download restrictions.
5. Fill footage entries with path, seconds, source_url, license, attribution and rights_verified (boolean). Ensure total duration is 60–90 seconds and each source clip is long enough. Set review_approved only after review.
6. Run python pipeline.py validate output/episode.json, then python pipeline.py render output/episode.json --output output/draft.mp4. This produces a silent vertical draft, not a finished narrated video.
7. Generate original narration with Piper (verify voice model license) or optional ElevenLabs (verify commercial plan rights). Add captions, narration, licensed background music, title and subscribe animation in an editor or FFmpeg. Check audio levels, duration and captions.
8. Prepare a titled thumbnail frame. Shorts thumbnail selection depends on YouTube's supported mobile UI.
9. Review final MP4, metadata, attribution and AI disclosure. Upload manually in YouTube Studio. No OAuth uploader is implemented.
10. Record analytics at 24 hours and 7 days; use retention and viewed-versus-swiped-away to improve future topics.
Never commit secrets, tokens, private footage or personal data. GitHub Actions usage and external services may have limits. 
