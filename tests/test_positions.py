from moviepy.editor import VideoFileClip, ColorClip, AudioFileClip, CompositeVideoClip
import captacity
import os
from gtts import gTTS

def get_test_dir():
    """Get the test directory path."""
    return os.path.dirname(os.path.abspath(__file__))

def create_test_audio(text="This is a test video to check caption positioning."):
    """Create test audio using text-to-speech."""
    test_dir = get_test_dir()
    output_file = os.path.join(test_dir, "test_audio.mp3")
    tts = gTTS(text=text, lang='en')
    tts.save(output_file)
    return output_file

def create_test_video(duration=5):
    """Create a simple test video with a colored background and audio."""
    test_dir = get_test_dir()
    output_file = os.path.join(test_dir, "test_video.mp4")
    
    # Create a clip with a colored background
    clip = ColorClip(size=(1080, 1920), color=(64, 64, 64), duration=duration)
    
    # Create test audio
    audio_file = create_test_audio()
    audio_clip = AudioFileClip(audio_file)
    
    # Combine video and audio
    final_clip = clip.set_audio(audio_clip)
    
    # Write the video file
    final_clip.write_videofile(output_file, fps=30)
    
    # Clean up audio file since we don't need it anymore
    os.remove(audio_file)
    
    return output_file

def test_all_positions(input_video):
    """Test all possible caption positions."""
    positions = [
        ("left", "top"), ("center", "top"), ("right", "top"),
        ("left", "center"), ("center", "center"), ("right", "center"),
        ("left", "bottom"), ("center", "bottom"), ("right", "bottom")
    ]
    
    test_dir = get_test_dir()
    outputs = []
    
    for x_pos, y_pos in positions:
        output_file = os.path.join(test_dir, f"output_{x_pos}_{y_pos}.mp4")
        outputs.append(output_file)
        print(f"\nTesting position: {x_pos}-{y_pos}")
        
        captacity.add_captions(
            video_file=input_video,
            output_file=output_file,
            position=(x_pos, y_pos),
            font_size=80,  # Smaller font for testing
            line_count=2,
            print_info=True
        )
        
        print(f"Created: {output_file}")
        
        # Verify the output file exists and has size > 0
        assert os.path.exists(output_file), f"Output file {output_file} was not created"
        assert os.path.getsize(output_file) > 0, f"Output file {output_file} is empty"
    
    return outputs

def main():
    try:
        # Create test video
        test_video = create_test_video()
        print(f"Created test video: {test_video}")
        
        # Test all positions
        output_files = test_all_positions(test_video)
        
        print("\nAll tests completed! Output files are in the tests directory:")
        for output_file in output_files:
            print(f"- {os.path.basename(output_file)}")
            
    except Exception as e:
        print(f"Error during testing: {e}")
        raise

if __name__ == "__main__":
    main() 