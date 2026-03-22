document.addEventListener('DOMContentLoaded', () => {
    const fileDropArea = document.getElementById('file-drop-area');
    const fileInput = document.getElementById('reference_audio');
    const fileMsg = document.querySelector('.file-msg');
    
    // Drag & Drop interactions
    fileInput.addEventListener('dragenter', () => fileDropArea.classList.add('is-active'));
    fileInput.addEventListener('dragleave', () => fileDropArea.classList.remove('is-active'));
    fileInput.addEventListener('drop', () => fileDropArea.classList.remove('is-active'));
    
    // Update filename text on select
    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length === 1) {
            fileMsg.textContent = `Selected: ${e.target.files[0].name}`;
            fileDropArea.style.borderColor = "var(--success)";
        } else {
            fileMsg.textContent = "Drag & drop your audio file or click to browse";
            fileDropArea.style.borderColor = "";
        }
    });

    // Form Submission
    const synthForm = document.getElementById('synth-form');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.querySelector('.btn-text');
    const spinner = document.querySelector('.spinner');
    
    const resultSection = document.getElementById('result-section');
    const audioPlayer = document.getElementById('audio-player');
    const downloadLink = document.getElementById('download-link');
    const errorMessage = document.getElementById('error-message');

    synthForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Hide previous results/errors
        resultSection.classList.add('hidden');
        errorMessage.classList.add('hidden');
        
        // Form Data
        const formData = new FormData(synthForm);
        
        // Show Loading State
        submitBtn.disabled = true;
        btnText.textContent = "Synthesizing... (May take a minute if downloading model)";
        spinner.classList.remove('hidden');

        try {
            const response = await fetch('/api/synthesize', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                // Try reading error as json
                let errText = await response.text();
                try {
                    const parsed = JSON.parse(errText);
                    errText = parsed.error || errText;
                } catch(e) {}
                throw new Error(errText);
            }

            // Create blob URL for audio
            const blob = await response.blob();
            const url = URL.createObjectURL(blob);
            
            // Set audio player source
            audioPlayer.src = url;
            downloadLink.href = url;
            
            // Show result
            resultSection.classList.remove('hidden');
            
            // Auto play
            audioPlayer.play();
            
        } catch (err) {
            console.error(err);
            errorMessage.textContent = err.message || "An unexpected error occurred.";
            errorMessage.classList.remove('hidden');
        } finally {
            // Restore button state
            submitBtn.disabled = false;
            btnText.textContent = "Generate Voice";
            spinner.classList.add('hidden');
        }
    });
});
