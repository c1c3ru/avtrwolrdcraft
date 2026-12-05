// Custom/SkeletonMultiColor (resources.assets path_id 108306), programa GLES2 de fragmento
// que amostra _SecondTex. Extraido por LZ4 do compressedBlob (UnityPy), 2026-12-04.
#ifdef FRAGMENT
#version 100

#ifdef GL_FRAGMENT_PRECISION_HIGH
    precision highp float;
#else
    precision mediump float;
#endif
precision highp int;
uniform 	mediump vec4 _PWC_Color_1;
uniform 	mediump vec4 _PWC_Color_2;
uniform 	mediump vec4 _LightColor;
uniform lowp sampler2D _MainTex;
uniform lowp sampler2D _SecondTex;
varying highp vec2 vs_TEXCOORD0;
varying highp vec4 vs_COLOR0;
#define SV_Target0 gl_FragData[0]
vec4 u_xlat0;
lowp vec4 u_xlat10_0;
vec3 u_xlat1;
lowp vec4 u_xlat10_1;
vec4 u_xlat2;
void main()
{
    u_xlat10_0.xyw = texture2D(_MainTex, vs_TEXCOORD0.xy).xyw;
    u_xlat1.xyz = u_xlat10_0.yyy * _PWC_Color_2.xyz;
    u_xlat10_0.xyz = u_xlat10_0.xxx * _PWC_Color_1.xyz + u_xlat1.xyz;
    u_xlat10_1 = texture2D(_SecondTex, vs_TEXCOORD0.xy);
    u_xlat2 = (-u_xlat10_0) + u_xlat10_1;
    u_xlat0 = u_xlat10_1.wwww * u_xlat2 + u_xlat10_0;
    u_xlat0 = u_xlat0 * vs_COLOR0;
    SV_Target0 = u_xlat0 * _LightColor;
    return;
}

#endif
