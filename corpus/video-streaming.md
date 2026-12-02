# Video Coding and Adaptive Streaming

## Principles of video compression
Raw video requires an enormous bit rate: 1080p at 30 frames per second with 8-bit 4:2:0 sampling needs about 750 Mbit/s. Video codecs reduce it by two to three orders of magnitude by exploiting spatial redundancy within a frame (intra prediction and transform coding with a DCT-like transform followed by quantisation and entropy coding) and temporal redundancy between frames (motion-compensated inter prediction). Quantisation is the step where information is lost, and the quantisation parameter controls the trade-off between bit rate and quality.

## Frame types and GOP structure
I-frames (intra) are coded independently and serve as random-access points, but they are the most expensive. P-frames are predicted from previous reference frames, and B-frames are predicted bidirectionally from past and future frames and are usually the smallest. A Group of Pictures (GOP) is the sequence of frames between two I-frames; long GOPs improve compression, while short GOPs speed up channel switching and limit error propagation after packet loss.

## Codec generations
H.264/AVC, standardised in 2003, is still the most widely supported codec. H.265/HEVC achieves roughly the same quality at about half the bit rate by using larger and more flexible coding tree units (up to 64x64 pixels) instead of 16x16 macroblocks, and it is widely used for 4K. AV1, developed by the Alliance for Open Media, is royalty-free and improves further on HEVC, and H.266/VVC is the latest ITU/MPEG standard, targeting another 50 % saving.

## Adaptive bitrate streaming
HTTP adaptive streaming, standardised as MPEG-DASH and implemented by Apple as HLS, encodes the same content at several bit rates and resolutions (the bitrate ladder) and cuts every version into segments of a few seconds. A manifest file (MPD in DASH, M3U8 playlist in HLS) describes the available representations. The client player estimates the available throughput and its buffer level and, segment by segment, requests the highest quality it can download without stalling. Because it uses ordinary HTTP over TCP, it works through CDNs and firewalls.

## Quality of experience
The main QoE impairments in streaming are initial start-up delay, rebuffering events, low average quality and frequent quality switches. Rebuffering is usually the most annoying for viewers, which is why adaptation algorithms are conservative. Objective metrics such as PSNR, SSIM and Netflix's VMAF are used to compare encodings against subjective scores.
