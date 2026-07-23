import xml.etree.ElementTree as ET
from xml.dom import minidom  # <--- Fixed typo here (minidom instead of minidox)


def create_davinci_xml(output_filename="Fair_Use_Review_Timeline.xml"):
    # Root element for Final Cut Pro 7 XML (standard NLE interchange format)
    xmeml = ET.Element("xmeml", version="5")
    sequence = ET.SubElement(xmeml, "sequence", id="Sequence1")

    # Timeline Metadata
    ET.SubElement(sequence, "name").text = "00_FAIR_USE_REVIEW_TIMELINE"
    ET.SubElement(sequence, "duration").text = "1800"  # 60 seconds at 30fps base

    rate = ET.SubElement(sequence, "rate")
    ET.SubElement(rate, "timebase").text = "30"
    ET.SubElement(rate, "ntsc").text = "FALSE"

    media = ET.SubElement(sequence, "media")
    video = ET.SubElement(media, "video")

    # Video Format Settings (1080p)
    format_elem = ET.SubElement(video, "format")
    sample_rate = ET.SubElement(format_elem, "samplecharacteristics")
    ET.SubElement(sample_rate, "width").text = "1920"
    ET.SubElement(sample_rate, "height").text = "1080"

    # --- TRACK 1: Background Layer ---
    track1 = ET.SubElement(video, "track")
    ET.SubElement(track1, "enabled").text = "TRUE"

    # --- TRACK 2: Trailer Clip Layer (Pre-sized to 75% Scale) ---
    track2 = ET.SubElement(video, "track")
    ET.SubElement(track2, "enabled").text = "TRUE"

    # Sample clip on Track 2 showing pre-applied scaling
    generator_clip = ET.SubElement(track2, "generatoritem", id="TrailerPlaceholder")
    ET.SubElement(generator_clip, "name").text = "TRAILER_PLACEHOLDER_BOX"
    ET.SubElement(generator_clip, "duration").text = "300"  # 10 seconds
    ET.SubElement(generator_clip, "start").text = "0"
    ET.SubElement(generator_clip, "end").text = "300"

    # Motion Effect (Scale down to 75% for Fair Use Box)
    effect = ET.SubElement(generator_clip, "effect")
    ET.SubElement(effect, "name").text = "Basic Motion"
    ET.SubElement(effect, "effectid").text = "basic"

    parameter_scale = ET.SubElement(effect, "parameter")
    ET.SubElement(parameter_scale, "parameterid").text = "scale"
    ET.SubElement(parameter_scale, "name").text = "Scale"
    ET.SubElement(parameter_scale, "value").text = "75"  # 75% scale factor

    # --- TRACK 3: Title Cards & Overlays ---
    track3 = ET.SubElement(video, "track")
    ET.SubElement(track3, "enabled").text = "TRUE"

    # Generate pretty-printed XML string
    xml_str = minidom.parseString(ET.tostring(xmeml)).toprettyxml(indent="  ")

    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(xml_str)

    print(f"✅ Successfully created: {output_filename}")


if __name__ == "__main__":
    create_davinci_xml()