shader_type canvas_item;
// Screen-space 16-bit look: quantizes what's behind this rect to a small
// number of levels per channel, with 4x4 ordered (Bayer) dithering, so the
// smooth SVG brushwork turns into dithered pixel paint. Put it on a ColorRect
// drawn after the scene. Lower `levels` for a cruder palette.

uniform sampler2D screen_tex : hint_screen_texture, filter_nearest;
uniform float levels : hint_range(2.0, 32.0) = 7.0;
uniform float dither : hint_range(0.0, 1.5) = 0.85;
uniform float warmth : hint_range(-0.2, 0.2) = 0.02;

const float BAYER[16] = float[16](
	0.0, 8.0, 2.0, 10.0,
	12.0, 4.0, 14.0, 6.0,
	3.0, 11.0, 1.0, 9.0,
	15.0, 7.0, 13.0, 5.0
);

void fragment() {
	vec3 c = texture(screen_tex, SCREEN_UV).rgb;
	c.r += warmth;
	c.b -= warmth;
	ivec2 p = ivec2(mod(FRAGCOORD.xy, 4.0));
	float b = BAYER[p.y * 4 + p.x] / 16.0 - 0.5;
	float n = levels - 1.0;
	c = floor(clamp(c, 0.0, 1.0) * n + 0.5 + b * dither) / n;
	COLOR = vec4(clamp(c, 0.0, 1.0), 1.0);
}
